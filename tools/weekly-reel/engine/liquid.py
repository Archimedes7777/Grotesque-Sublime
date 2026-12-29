"""Crawling-texture engine: a still composition whose texture flows, with faces pushing up through it."""
import math

import cv2
import numpy as np

from .assets import find_axis, read_frames
from .common import FPS, H, MODELS, SWEEPS, W, fbm, sst, swell

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
GREY = np.array([.16, .52, .32], np.float32)


def depth(bgr):
    """Relative depth, 0 far to 1 near, from MiDaS small."""
    import onnxruntime as ort
    o = ort.SessionOptions()
    o.intra_op_num_threads = 2
    s = ort.InferenceSession(f'{MODELS}/model-small.onnx', o, providers=['CPUExecutionProvider'])
    x = cv2.resize(bgr[..., ::-1], (256, 256), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32)
    d = s.run(None, {s.get_inputs()[0].name: x})[0].squeeze()
    d = ((d - d.min()) / (d.max() - d.min())).astype(np.float32)
    return cv2.resize(d, (bgr.shape[1], bgr.shape[0]), interpolation=cv2.INTER_CUBIC)


def even(l, k=.6):
    c = cv2.createCLAHE(2.2, (8, 8)).apply((np.clip(l, 0, 1) * 255).astype(np.uint8)).astype(np.float32) / 255
    return l * (1 - k) + c * k


def base_image(s, clips):
    """A 1080x1920 bed from one frame, optionally mirrored left-right and folded top-bottom to fill the height."""
    g = read_frames(clips[s['clip']], s['frame'], 1)[0]
    if s.get('axis'):
        w, ax = g.shape[1], find_axis(g, s['axis'], .02)[0]
        x = int(ax * w)
        m = min(x, w - x)
        half = g[:, x:x + m] if s.get('side', 1) > 0 else g[:, x - m:x][:, ::-1]
        g = np.concatenate([half[:, ::-1], half], 1)
    z = s.get('zoom', 1.) * W / g.shape[1]
    g = cv2.resize(g, None, fx=z, fy=z, interpolation=cv2.INTER_LANCZOS4 if z > 1 else cv2.INTER_AREA)
    top = int(s.get('centre', .5) * H - s.get('focus', .5) * g.shape[0])
    left = (W - g.shape[1]) // 2
    return cv2.warpAffine(g, np.float32([[1, 0, left], [0, 1, top]]), (W, H), borderMode=cv2.BORDER_REFLECT_101)


def face(s, clips):
    """Mirrored luminance, depth and a soft mask for a face that will surface."""
    g = read_frames(clips[s['clip']], s['frame'], 1)[0]
    h, w = g.shape[:2]
    x = int((s['axis'] if s.get('exact') else find_axis(g, s['axis'])[0]) * w)
    half = g[:, x:] if s.get('side', 1) > 0 else g[:, :x][:, ::-1]
    g = np.concatenate([half[:, ::-1], half], 1)
    z = s.get('zoom', 1.) * W / w
    g = cv2.bilateralFilter(cv2.resize(g, None, fx=z, fy=z, interpolation=cv2.INTER_LANCZOS4), 7, 28, 5)
    d, f = depth(g), g.astype(np.float32) / 255
    l = even(f.max(2) * .5 + f @ np.array([.15, .5, .35], np.float32) * .5, .5)
    h, w = l.shape
    y, xx = np.mgrid[0:h, 0:w]
    cy, (rx, ry) = s['anchor'] * h, s.get('oval', (.36, .42))
    m = 1 - sst(.80, 1.12, np.sqrt(((xx - w / 2) / (rx * W)) ** 2 + ((y - cy) / (ry * W)) ** 2))
    mv = np.float32([[1, 0, 0], [0, 1, int(h / 2 - cy)]])
    f = lambda v: cv2.warpAffine(v.astype(np.float32), mv, (w, h))
    m = f(m)
    return dict(l=f(l) * s.get('gain', 1.), d=f(cv2.GaussianBlur(d, (0, 0), 4)) * m, m=m, cy=s.get('at', .45) * H, t0=s['from'], t1=s['to'])


class Liquid:
    def __init__(self, cfg, work):
        self.T, self.bpm = cfg['frames'] / FPS, cfg['bpm']
        g, b = base_image(cfg['base'], cfg['clips']), cfg['base']
        beat = 60 / self.bpm
        self.faces = [face(dict(f, **{'from': f['from'] * beat, 'to': f['to'] * beat}), cfg['clips']) for f in cfg['faces']]
        self.pals = SWEEPS[cfg['palette']]
        self.adv, self.turns = cfg.get('advance', 34), round(cfg.get('speed', .8) * self.T)
        cx, cy, swirl = W * b.get('eye_x', .5), H * b.get('eye_y', .45), b.get('swirl', .55)
        r = np.sqrt((XX - cx) ** 2 + (YY - cy) ** 2) + 40
        ux, uy = (XX - cx) / r, (YY - cy) / r
        if b.get('mirror_flow'):
            swirl = swirl * np.tanh((XX - cx) / 90)          # opposite spin on each side keeps the picture symmetrical
        fx, fy = ux - swirl * uy, uy + swirl * ux
        q = np.sqrt(fx ** 2 + fy ** 2) + 1e-3
        self.vx, self.vy = fx / q, fy / q
        self.low, self.bands = self.split(even(g.astype(np.float32) / 255 @ GREY))
        self.D, self.nt = cv2.GaussianBlur(depth(g), (0, 0), 6), [fbm(i + 20) for i in range(4)]

    def split(self, l):
        """Octave bands plus their Riesz quadrature along the local edge direction. Rotating the pair moves the phase."""
        P = 64
        a = cv2.copyMakeBorder(l, P, P, P, P, cv2.BORDER_REFLECT)
        h, w = a.shape
        F, fy, fx = np.fft.rfft2(a), np.fft.fftfreq(h)[:, None], np.fft.rfftfreq(w)[None]
        k = np.sqrt(fx * fx + fy * fy)
        k[0, 0] = 1e-9
        lk, inv, out = np.log2(k), lambda z: np.fft.irfft2(z, s=(h, w)), []
        cut = lambda z: z[P:-P, P:-P].astype(np.float32)
        for i, c in enumerate((-2.2, -3.2, -4.2, -5.2, -6.2)):
            m = np.cos(np.clip(lk - c, -1, 1) * np.pi / 2) ** 2
            m = np.where(lk > c, 1, m) if i == 0 else m
            b, r1, r2 = inv(F * m), inv(F * m * (-1j * fx / k)), inv(F * m * (-1j * fy / k))
            jx, jy, jxy = (cv2.GaussianBlur(v, (0, 0), 2 * 2 ** i) for v in (r1 * r1, r2 * r2, r1 * r2))
            th = .5 * np.arctan2(2 * jxy, jx - jy)
            nx, ny, b, r1, r2 = map(cut, (np.cos(th), np.sin(th), b, r1, r2))
            out.append((b, (r1 * nx + r2 * ny) * np.tanh(5 * (nx * self.vx + ny * self.vy))))
        low = np.where(lk < -6.2, 1 - np.cos(np.clip(lk + 6.2, -1, 1) * np.pi / 2) ** 2, 0)
        return cut(inv(F * low)), out

    def noise(self, i, sc, ox, oy):
        y, x = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32)
        n = cv2.remap(self.nt[i], ((x * 8 / sc + ox) % 512).astype(np.float32), ((y * 8 / sc + oy) % 512).astype(np.float32), 1, borderMode=cv2.BORDER_WRAP)
        return cv2.resize(n, (W, H), interpolation=cv2.INTER_LINEAR)

    def surfacing(self, t, n1, n2, n3):
        fd, fl, fm = (np.zeros((H, W), np.float32) for _ in range(3))
        for f in self.faces:
            for off in (-self.T, 0, self.T):
                a = (t - off - f['t0']) / (f['t1'] - f['t0'])
                if not 0 < a < 1:
                    continue
                e = float(sst(0, .42, a) * sst(0, .36, 1 - a))
                z = .86 + .2 * a
                mx = ((XX - W / 2) / z + f['l'].shape[1] / 2 + 30 * n2 * (1 - e)).astype(np.float32)
                my = ((YY - f['cy']) / z + f['l'].shape[0] / 2 + 30 * n1 * (1 - e)).astype(np.float32)
                d, l, m = (cv2.remap(f[v], mx, my, 1) for v in 'dlm')
                rv = sst(0, .35, e * 1.45 - .45 * (1 - d) - .18 * (n3 * .5 + .5))
                fd += d * m * rv * e
                fl += l * m * rv
                fm += m * rv * e
        return cv2.GaussianBlur(fd, (0, 0), 7), fl, fm

    def render(self, t):
        ph = 2 * math.pi * t / self.T
        pulse = swell(t * self.bpm / 60)
        n1 = self.noise(0, 3.2, 40 * math.cos(ph), 40 * math.sin(ph))
        n2 = self.noise(1, 2.6, 40 * math.sin(ph), 40 * math.cos(ph))
        n3 = self.noise(2, 4.2, 30 * math.cos(ph + 1), 30 * math.sin(ph + 1))
        th = ph * self.turns - 1.1 * n1
        ct, st, L = np.cos(th), np.sin(th), self.low.copy()
        for (b, q), g in zip(self.bands, (.72, .95, 1.08, 1.05, 1.0)):
            L += g * (b * ct + q * st)
        fd, fl, fm = self.surfacing(t, n1, n2, n3)
        gx, gy = cv2.Sobel(fd, 5, 1, 0, ksize=5) / 16, cv2.Sobel(fd, 5, 0, 1, ksize=5) / 16
        # two half-offset flow phases cross-fade, so the texture travels for ever without stretching
        p1 = (t / (self.T / round(self.T / 2.6))) % 1
        p2, w2 = (p1 + .5) % 1, abs(2 * p1 - 1)
        w1, cx, cy = 1 - w2, W / 2, H * .45
        zz = .965 - .009 * pulse + .012 * math.cos(ph * 2) - .10 * fd
        bx, by = (XX - cx) * zz + cx + 15 * n1 - 520 * gx, (YY - cy) * zz + cy + 15 * n2 - 520 * gy

        def flow(p):
            o = (p - .5) * self.adv
            return cv2.remap(L, (bx - self.vx * o).astype(np.float32), (by - self.vy * o).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
        X = w1 * flow(p1) + w2 * flow(p2)
        mu = cv2.resize(cv2.GaussianBlur(cv2.resize(X, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 5), (W, H))
        X = mu + (X - mu) * (1.12 + .84 * min(w1, w2))
        X = X * (1 - .90 * fm) + fm * .90 * np.clip(fl * (.82 + .36 * X) + .12 * (X - mu), 0, 1.2)
        hd = cv2.GaussianBlur(X, (0, 0), 1.2) * 7 + cv2.GaussianBlur(X, (0, 0), 6) * 26 + cv2.GaussianBlur(fd, (0, 0), 5) * 230 + self.D * 40
        gx, gy = cv2.Sobel(hd, 5, 1, 0, ksize=3) / 8, cv2.Sobel(hd, 5, 0, 1, ksize=3) / 8
        nz, a = 1 / np.sqrt(gx * gx + gy * gy + 1), ph * 3 - .9
        v = np.array([math.cos(a) * .75, -.55 + .3 * math.sin(a), .75])
        v /= np.linalg.norm(v)
        hv = v + [0, 0, 1]
        hv /= np.linalg.norm(hv)
        dif = np.clip((-gx * v[0] - gy * v[1] + v[2]) * nz, 0, 1)
        sp = np.clip((-gx * hv[0] - gy * hv[1] + hv[2]) * nz, 0, 1) ** 30
        V = np.clip((X * (.34 + .98 * dif) + .20 * sp * (.4 + X) + .02) * 1.08, 0, 1)
        n, ii = len(self.pals), (V * 255).astype(np.int32)
        u = (t / self.T * n - (XX / W - .5) - .28 * (YY / H - .5) - .20 * n3) % n
        i0, PA = np.floor(u).astype(np.int32), np.stack(self.pals)
        fr = sst(.18, .92, u - i0)[..., None]
        C = PA[i0 % n, ii] * (1 - fr) + PA[(i0 + 1) % n, ii] * fr + sp[..., None] * (.10 + .10 * pulse) * np.array([1, .95, .85], np.float32)
        sm = cv2.GaussianBlur(cv2.resize(np.clip(C - .7, 0, 1), (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 6)
        C = C + cv2.resize(sm, (W, H)) * (.6 + .25 * pulse)
        r = np.sqrt(((XX / W - .5) * 1.5) ** 2 + ((YY / H - .5) * 1.9) ** 2)
        C *= (1 - .45 * sst(.55, 1.25, r))[..., None]
        C = np.clip(C / (1 + .12 * C) * 1.08, 0, 1) * 255 + np.random.default_rng(int(t * FPS)).normal(0, 1.8, (H, W, 1)).astype(np.float32)
        return np.clip(C, 0, 255).astype(np.uint8)
