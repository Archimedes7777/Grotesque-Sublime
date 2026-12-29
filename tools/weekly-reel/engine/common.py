"""Shared maths, palettes and lighting."""
import math
import os
import subprocess

import cv2
import numpy as np

cv2.setNumThreads(1)
FPS = 30
W, H = 1080, 1920          # full frame
HW = W // 2                # mirrored engines draw x in [0, 540) and reflect it
Q = 4                      # shape fields are computed at quarter size
MODELS = os.environ.get('REEL_MODELS', os.path.expanduser('~/.cache/weekly-reel'))


def fbm(seed, n=512, b=2.2):
    """Seamless fractal noise, roughly in [-1.6, 1.6]."""
    r = np.random.default_rng(seed).normal(size=(n, n))
    fy, fx = np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]
    k = np.sqrt(fx * fx + fy * fy)
    k[0, 0] = 1
    a = np.real(np.fft.ifft2(np.fft.fft2(r) * k ** -b * (k > 2.5 / n) * (k < 40 / n)))
    return np.clip(a / (a.std() * 2), -1.6, 1.6).astype(np.float32)


def sst(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def eo(x):
    return 1 - (1 - min(max(x, 0), 1)) ** 3


def swell(b, at=.32, k=3.6):
    """Smooth beat envelope. A hard kick would jolt the whole picture in one frame."""
    p, e = (b + .4 * at) % 1, math.exp(-k)
    f = lambda q: (math.exp(-k * q) - e) / (1 - e)
    return .5 - .5 * math.cos(math.pi * p / at) if p < at else f((p - at) / (1 - at))


def ramp(*stops):
    """256-entry BGR colour ramp from (position, r, g, b) stops."""
    x = [s[0] * 255 for s in stops]
    c = np.array([s[:0:-1] for s in stops], np.float32)
    return np.stack([np.interp(np.arange(256), x, c[:, i]) for i in range(3)], 1).astype(np.float32) / 255


# Mirrored engines: warm parts of the art take one ramp, cool parts the other. la/lb are light colours (BGR).
PALETTES = dict(
    violet=dict(cool=ramp((0, 3, 1, 10), (.18, 30, 12, 92), (.42, 98, 52, 214), (.68, 58, 176, 240), (1, 228, 248, 255)),
                warm=ramp((0, 6, 1, 12), (.2, 74, 8, 88), (.45, 222, 30, 160), (.7, 255, 112, 112), (1, 255, 232, 214)),
                mix=.52, la=(1.0, .92, .62), lb=(.78, .42, 1.0)),
    acid=dict(cool=ramp((0, 1, 6, 8), (.18, 2, 44, 52), (.42, 8, 142, 104), (.68, 140, 232, 60), (1, 250, 255, 206)),
              warm=ramp((0, 9, 2, 4), (.2, 92, 10, 44), (.45, 238, 52, 36), (.7, 255, 158, 34), (1, 255, 244, 206)),
              mix=.46, la=(.72, 1.0, .9), lb=(.35, .55, 1.0)),
    inferno=dict(cool=ramp((0, 1, 4, 10), (.18, 4, 26, 58), (.42, 0, 96, 138), (.68, 26, 206, 206), (1, 226, 255, 248)),
                 warm=ramp((0, 10, 1, 2), (.2, 98, 6, 14), (.45, 236, 48, 14), (.7, 255, 148, 26), (1, 255, 240, 190)),
                 mix=.48, la=(.70, .88, 1.0), lb=(1.0, .72, .28)),
    candy=dict(cool=ramp((0, 6, 2, 22), (.18, 24, 18, 110), (.42, 20, 118, 226), (.68, 92, 228, 232), (1, 244, 255, 250)),
               warm=ramp((0, 16, 0, 18), (.2, 116, 6, 84), (.45, 250, 40, 128), (.7, 255, 156, 92), (1, 255, 246, 200)),
               mix=.44, la=(.95, 1.0, .86), lb=(.92, .46, 1.0)),
    toxic=dict(cool=ramp((0, 3, 2, 12), (.18, 28, 14, 70), (.42, 88, 40, 176), (.68, 160, 116, 255), (1, 240, 232, 255)),
               warm=ramp((0, 4, 6, 1), (.2, 30, 60, 4), (.45, 110, 186, 8), (.7, 206, 248, 40), (1, 252, 255, 200)),
               mix=.50, la=(.72, 1.0, .82), lb=(1.0, .5, .74)),
)

# Crawling-texture engine: dark-to-light ramps that sweep across the picture in turn.
SWEEPS = dict(
    clash=[ramp((0, 10, 2, 0), (.22, 96, 14, 4), (.5, 246, 92, 10), (.76, 255, 186, 40), (1, 255, 248, 214)),
           ramp((0, 8, 0, 16), (.22, 70, 4, 96), (.5, 236, 20, 150), (.76, 255, 120, 170), (1, 214, 250, 255)),
           ramp((0, 2, 2, 20), (.22, 34, 14, 128), (.5, 92, 60, 240), (.76, 60, 196, 255), (1, 240, 236, 255)),
           ramp((0, 14, 0, 4), (.22, 112, 0, 24), (.5, 250, 40, 30), (.76, 255, 140, 96), (1, 200, 255, 244)),
           ramp((0, 0, 8, 14), (.22, 0, 58, 84), (.5, 0, 176, 150), (.76, 130, 246, 90), (1, 255, 255, 196))],
    idol=[ramp((0, 6, 3, 1), (.22, 62, 30, 6), (.5, 206, 138, 26), (.76, 255, 216, 98), (1, 255, 252, 226)),
          ramp((0, 0, 7, 12), (.22, 0, 52, 78), (.5, 0, 168, 176), (.76, 96, 240, 214), (1, 236, 255, 246)),
          ramp((0, 12, 0, 14), (.22, 92, 2, 78), (.5, 244, 28, 128), (.76, 255, 134, 150), (1, 255, 238, 220)),
          ramp((0, 4, 2, 20), (.22, 44, 16, 126), (.5, 122, 66, 244), (.76, 150, 178, 255), (1, 244, 240, 255))],
)


def relight(c, dome, t, pulse, bar, ph, pal):
    """Colour grade and light a mirrored half frame, then unfold it to full width."""
    c = np.clip(c, 0, 1.6)
    l = c @ np.array([.13, .58, .29], np.float32)
    hd = cv2.GaussianBlur(l, (0, 0), 1.3) * 9 + cv2.GaussianBlur(l, (0, 0), 5) * 20 + cv2.GaussianBlur(dome, (0, 0), 3) * 95
    gx, gy = cv2.Sobel(hd, 5, 1, 0, ksize=3) / 8, cv2.Sobel(hd, 5, 0, 1, ksize=3) / 8
    nz = 1 / np.sqrt(gx * gx + gy * gy + 1)
    nx, ny = -gx * nz, -gy * nz

    def light(a, z):
        v = np.array([math.cos(a), math.sin(a), z])
        return v / np.linalg.norm(v)
    v1, v2 = light(-.95 + .55 * math.sin(ph * 4), .62), light(.8 + .5 * math.cos(ph * 3), .35)
    d1 = np.clip(nx * v1[0] + ny * v1[1] + nz * v1[2], 0, 1)
    d2 = np.clip(-nx * .8 * v2[0] + ny * v2[1] + nz * v2[2], 0, 1)
    hv = v1 + np.array([0, 0, 1])
    hv /= np.linalg.norm(hv)
    sp = np.clip(nx * hv[0] + ny * hv[1] + nz * hv[2], 0, 1) ** 42
    warm = (1 / (1 + np.exp(-7 * ((c[..., 2] - .62 * c[..., 0] - .38 * c[..., 1]) / (l + .12) - .10))))[..., None]
    ii = (np.clip(l * 1.12, 0, 1) * 255).astype(np.int32)
    g = pal['cool'][ii] * (1 - warm) + pal['warm'][ii] * warm
    mu = l[..., None]
    c = (mu + (c - mu) * 1.25) * (1 - pal['mix']) + g * pal['mix']
    la, lb = np.array(pal['la'], np.float32), np.array(pal['lb'], np.float32)
    c = c * (.34 + (1.02 + .12 * pulse) * d1[..., None] * (.55 + .45 * la) + .62 * d2[..., None] * lb)
    c += sp[..., None] * la * (.34 + .2 * bar) * (.25 + mu)
    sm = cv2.resize(np.clip(c - .62, 0, 1), (HW // 8, H // 8), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(cv2.copyMakeBorder(sm, 0, 0, 20, 0, cv2.BORDER_REFLECT), (0, 0), 6)[:, 20:]
    c += cv2.resize(sm, (HW, H), interpolation=cv2.INTER_LINEAR) * (.75 + .25 * pulse)
    yv, xv = np.linspace(-1, 1, H, dtype=np.float32)[:, None], np.linspace(0, 1, HW, dtype=np.float32)[None]
    c *= (1 - .42 * sst(.55, 1.45, np.sqrt(xv ** 2 * .8 + yv ** 2)))[..., None]
    c = np.clip(c, 0, None)
    c = np.clip(c / (1 + .18 * c) * 1.10, 0, 1) * 255
    c += np.random.default_rng(int(t * FPS)).normal(0, 1.6, (H, HW, 1)).astype(np.float32)
    o = np.clip(c, 0, 255).astype(np.uint8)
    return np.concatenate([o[:, ::-1], o], 1)


BT709 = ['-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']


def write_chunk(engine, i0, i1, out):
    """Render frames i0..i1 to a near-lossless chunk."""
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
                          '-threads', '1', '-g', '60', *BT709, out], stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(engine.render(i / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(f'ffmpeg failed on {out}')
