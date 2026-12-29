"""Turn a moment in a clip into a mirrored, sharpened half-image sequence."""
import json
import os

import cv2
import numpy as np

from .common import MODELS


class Upscaler:
    """Real-ESRGAN x2 on the CPU through ncnn."""

    def __init__(self, threads=2):
        import ncnn
        self.ncnn, self.net = ncnn, ncnn.Net()
        self.net.opt.num_threads, self.net.opt.use_vulkan_compute = threads, False
        self.net.load_param(f'{MODELS}/realesr-animevideov3-x2.param')
        self.net.load_model(f'{MODELS}/realesr-animevideov3-x2.bin')

    def __call__(self, bgr):
        x = np.ascontiguousarray(bgr[:, :, ::-1].transpose(2, 0, 1).astype(np.float32) / 255)
        e = self.net.create_extractor()
        e.input('data', self.ncnn.Mat(x))
        y = np.array(e.extract('output')[1]).transpose(1, 2, 0)[:, :, ::-1]
        return np.clip(y * 255 + .5, 0, 255).astype(np.uint8)


def read_frames(path, start, count):
    c, out = cv2.VideoCapture(path), []
    c.set(cv2.CAP_PROP_POS_FRAMES, start)
    for _ in range(count):
        ok, g = c.read()
        if not ok:
            break
        out.append(g)
    if not out:
        raise SystemExit(f'No frames at {start} in {path}')
    return out


def find_axis(g, guess, reach=.035):
    """Best mirror line near a guess (fractions of width), with its symmetry score."""
    w = g.shape[1]
    s = cv2.GaussianBlur(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), (0, 0), w / 200).astype(np.float32)
    best = (-9., guess * w)
    for x in np.arange((guess - reach) * w, (guess + reach) * w, max(1, w / 600)).astype(int):
        m = int(min(x, w - x, .3 * w))
        if m > .08 * w:
            a, b = s[:, x:x + m].ravel(), s[:, x - m:x][:, ::-1].ravel()
            best = max(best, (np.corrcoef(a, b)[0, 1] if a.std() and b.std() else 0., x))
    return best[1] / w, best[0]


def half(g, spec, axis):
    """The half picture to the chosen side of the axis; column 0 lies on the axis."""
    h, w = g.shape[:2]
    y0, y1 = (int(v * h) for v in spec.get('rows', (0, 1)))
    x, hw = int(axis * w), int(spec.get('half_width', .5) * w)
    a = g[y0:y1, x:x + hw] if spec.get('side', 1) > 0 else g[y0:y1, max(0, x - hw):x][:, ::-1]
    return np.ascontiguousarray(a)


PIXELS = ('clip', 'frame', 'count', 'axis', 'exact', 'side', 'rows', 'half_width', 'rotate', 'denoise')


def build(name, spec, clips, work, up):
    """Cut, mirror, denoise and upscale one asset. Geometry is stored in upscaled pixels."""
    out = f'{work}/assets/{name}'
    old = json.load(open(out + '.json')) if os.path.exists(out + '.json') else None
    if old and all(old['spec'].get(k) == spec.get(k) for k in PIXELS):
        size, axis = old['size'], old['axis']               # only the geometry changed, so keep the pixels
    else:
        size, axis = extract(name, spec, clips, out, up)
    w, h = size
    y0 = int(spec.get('rows', (0, 1))[0] * h)
    ow, oh = spec.get('opening', (.12, .1))
    meta = dict(spec=spec, size=size, axis=axis, anchor=(spec['anchor'] * h - y0) * 2, opening=(ow * w * 2, oh * h * 2))
    json.dump(meta, open(out + '.json', 'w'))


def extract(name, spec, clips, out, up):
    fr = read_frames(clips[spec['clip']], spec['frame'], spec.get('count', 10))
    h, w = fr[0].shape[:2]
    tiny = [cv2.resize(g, (48, 48), interpolation=cv2.INTER_AREA).astype(int) for g in fr]
    step = [np.abs(p - q).mean() for p, q in zip(tiny, tiny[1:])]
    if step and max(step) > 24 and max(step) > 2.5 * np.median(step):
        raise SystemExit(f'{name}: frames {spec["frame"]} to {spec["frame"] + len(fr) - 1} cross a cut after frame {spec["frame"] + int(np.argmax(step))}')
    light = [g.mean() for g in tiny]
    if step and (max(step) > 12 or max(light) > 1.1 * min(light)):
        print(f'NOTE  {name}: the source flashes or moves fast (largest step {max(step):.0f}, brightness {min(light):.0f} to {max(light):.0f}). '
              'Pick calmer frames, or set "count" to 1, or the flicker check may fail.', flush=True)
    if spec.get('rotate'):
        m = cv2.getRotationMatrix2D((spec['axis'] * w, spec['anchor'] * h), spec['rotate'], 1)
        fr = [cv2.warpAffine(g, m, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101) for g in fr]
    axis = spec['axis'] if spec.get('exact') else find_axis(fr[len(fr) // 2], spec['axis'])[0]
    res = []
    for g in fr:
        a = half(g, spec, axis)
        d = spec.get('denoise', 2)
        res.append(up(cv2.fastNlMeansDenoisingColored(a, None, d, 3, 3, 9) if d else a))
    np.save(out + '.npy', np.stack(res))
    return (w, h), axis


class Library:
    """Memory-mapped assets with small pyramids and ping-pong playback."""

    def __init__(self, work):
        self.work, self.c = work, {}

    def get(self, k):
        if k not in self.c:
            p = f'{self.work}/assets/{k}'
            self.c[k] = (np.load(p + '.npy', mmap_mode='r'), json.load(open(p + '.json')), {})
        return self.c[k]

    def frame(self, k, i, level=0):
        a, _, ch = self.get(k)
        n = len(a)
        j = i % (2 * n - 2) if n > 1 else 0
        j = j if j < n else 2 * n - 2 - j
        if (j, level) not in ch:
            if len(ch) > 8:
                ch.clear()
            f = np.asarray(a[j])
            ch[j, level] = cv2.resize(f, None, fx=.5 ** level, fy=.5 ** level, interpolation=cv2.INTER_AREA) if level else f
        return ch[j, level]
