"""Mirrored engines: `totem` (faces grow out of each other) and `portal` (an endless zoom, each face born inside the last)."""
import math

import cv2
import numpy as np

from .assets import Library
from .common import FPS, H, HW, PALETTES, Q, eo, fbm, relight, sst, swell

h, w = H // Q, HW // Q
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
xx, yy = (xx + .5) * Q, (yy + .5) * Q
NOISE = [fbm(i) for i in range(6)]


def noise(i, sc, ox, oy):
    return cv2.remap(NOISE[i], ((xx / sc + ox) % 512).astype(np.float32), ((yy / sc + oy) % 512).astype(np.float32), 1, borderMode=cv2.BORDER_WRAP)


def full(a):
    return cv2.resize(a.astype(np.float32), (HW, H), interpolation=cv2.INTER_LINEAR)


class Mirror:
    def __init__(self, cfg, work):
        self.T, self.bpm = cfg['frames'] / FPS, cfg['bpm']
        self.beat = 60 / self.bpm
        self.pal, self.lib = PALETTES[cfg['palette']], Library(work)
        self.buds = sorted(self.plan(cfg), key=lambda b: b['t'])

    def clock(self, t):
        ph, bt = 2 * math.pi * t / self.T, t / self.beat
        return ph, swell(bt), swell(bt / 4, .09, 5)

    def live(self, t):
        """Everything born by time t, including the previous pass of the loop, oldest first."""
        out = [(t - b['t'] - off, i, b) for off in (-self.T, 0) for i, b in enumerate(self.buds) if t - b['t'] - off >= 0]
        out.sort(key=lambda z: -z[0])
        mains = [j for j, z in enumerate(out) if not z[2].get('eye')]
        return out[mains[-4] if len(mains) > 3 else 0:]

    def wobble(self, ph, amp):
        ux = amp * noise(0, 3.1, 60 * math.cos(2 * ph), 60 * math.sin(2 * ph)) * np.minimum(xx / 110, 1)
        return xx + ux, yy + amp * 1.15 * noise(1, 3.4, 50 * math.sin(2 * ph), 50 * math.cos(2 * ph))

    def sample(self, k, i, ax, ay, z):
        """Sample asset k at offsets (ax, ay) from its anchor, z screen pixels per asset pixel. Fades past top and bottom."""
        lv = 0 if z > .6 else 1 if z > .3 else 2
        img, f, (_, m, _) = self.lib.frame(k, i, lv), .5 ** lv, self.lib.get(k)
        sx, sy = ax / z * f, (m['anchor'] + ay / z) * f
        ih, iw = img.shape[:2]
        la = cv2.remap(img, full(sx), full(sy), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101).astype(np.float32) / 255
        ed = np.maximum(np.maximum(-sy, sy - ih), sx - iw)
        return la * full(1 - .85 * sst(0, ih * .22, ed))[..., None] if ed.max() > 0 else la


class Portal(Mirror):
    """Every new face opens inside the previous one's mouth and the camera never stops falling in."""

    def plan(self, cfg):
        n = cfg['beats_per_face']
        self.P = n * self.beat
        self.K = math.log(cfg.get('zoom_per_face', 4.2)) / self.P
        self.cy = cfg.get('centre', .50) * H
        order = cfg['order']
        if len(order) * n != cfg['bars'] * 4:
            raise SystemExit(f'{len(order)} faces x {n} beats must equal {cfg["bars"] * 4} beats')
        return [dict(k=k, t=i * self.P, natural=cfg['assets'][k].get('natural', .62), gain=cfg['assets'][k].get('gain', 1.)) for i, k in enumerate(order)]

    def scale(self, b, a, warp):
        return b['natural'] * math.exp(self.K * (a - self.P + warp))

    def render(self, t):
        ph, pulse, bar = self.clock(t)
        warp = .035 * self.beat * math.sin(2 * math.pi * (t / self.beat - .12))      # the fall surges with the beat
        cy = self.cy + 34 * math.sin(ph) + 18 * math.sin(3 * ph + 1)
        X, Y = self.wobble(ph, 11 + 5 * pulse)
        live = self.live(t)
        c, dome, prev = None, None, None
        for a, i, b in live:
            z = self.scale(b, a, warp)
            la = self.sample(b['k'], int(a * FPS), X, Y - cy, z) * b['gain']
            if prev is None:
                c, dome = la, np.ones_like(xx)
            else:
                pz, pm = prev
                rx, ry = pm['opening'][0] * pz, pm['opening'][1] * pz
                g = a / self.P
                sd = (i * 37) % 400
                n = noise(2 + i % 3, 2.6, sd + 9 * a, sd * 1.7 - 7 * a)
                d = np.sqrt((xx / rx) ** 2 + ((yy - cy) / ry) ** 2) * (1 + .20 * n * max(.35, 1 - .3 * g)) + .03 * noise(5, 1.0, sd + 4 * a, sd)
                r = eo(a / (.5 * self.P)) * (.94 + .22 * g) + 2.6 * max(0, g - .8) ** 2
                e = full(r - d)
                px = 3.2 / max(ry, 40)
                m = sst(-px, px, e)
                la *= (.12 + .88 * sst(0, .6, g))                                    # it lights up as it leaves the throat
                deep = 1 - .80 * np.exp(-np.maximum(e, 0) * 5.5) * (1 - .6 * sst(.6, 1.3, g))
                la *= deep[..., None]
                rim = np.exp(-((e + .012) / .022) ** 2) * (1 - m) * min(1, .2 + math.exp(-1.6 * g))
                c *= (1 - .55 * np.exp(-np.maximum(-e, 0) * 9))[..., None]
                c += (la - c) * m[..., None]
                c += rim[..., None] * np.array(self.pal['la'], np.float32) * (.34 + .34 * pulse)
                mq = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)
                dome = dome * (1 - mq) + mq * (1 - .55 * np.exp(-np.maximum(r - d, 0) * 3))
            prev = z, self.lib.get(b['k'])[1]
        return relight(c, full(dome), t, pulse, bar, ph, self.pal)


class Totem(Mirror):
    """Faces bud out of one another in a stack, with small eyes opening between them."""

    def plan(self, cfg):
        a, order, bars = cfg['assets'], cfg['order'], cfg['bars']
        r = np.random.default_rng(cfg.get('seed', 5))
        slots = cfg.get('pattern', [0, 3, 6])
        beats = [8 * c + o for c in range(bars // 2) for o in slots]
        if len(order) != len(beats):
            raise SystemExit(f'This pattern needs {len(beats)} entries in "order", found {len(order)}')
        ys = cfg.get('heights', [760, 980, 1040, 900, 820, 1000, 1180, 760, 980, 1100, 820, 1080])
        n, out = len(set(order)), []
        for i, (k, bt) in enumerate(zip(order, beats)):
            s = a[k]
            out.append(dict(k=k, t=bt * self.beat, dx=0, dy=ys[i % len(ys)], sc=s['scale'] * (1. if i < n else 1.25 if i % 2 else .92),
                            rx=330, ry=430, dur=s.get('grow', 1.4), gain=s.get('gain', 1.)))
        eyes, j = [k for k in a if 'eye' in a[k]], 0
        for bt in np.arange(6, 4 * bars, 1.):
            if not eyes or (bt < 2 * bars and bt % 2):
                continue
            k = eyes[int(r.integers(len(eyes)))]
            ex, ey, er = a[k]['eye']                       # offset from the axis, row and radius, in source fractions
            size, lane = float(r.uniform(56, 118)), (180, 330, 430)[j % 3] + r.uniform(-40, 40)
            out.append(dict(k=k, t=(bt + .5) * self.beat, dx=lane, dy=[1500, 330, 1720, 860, 1240, 560][j % 6] + r.uniform(-90, 90),
                            eye=(ex, ey, er), rx=size, ry=size, dur=.5, gain=1.))
            j += 1
        return out

    def render(self, t):
        ph, pulse, bar = self.clock(t)
        X, Y = self.wobble(ph, 30 + 12 * pulse)
        layers = []
        for a, i, b in self.live(t):
            sd, eye = (i * 37) % 400, 'eye' in b
            n = noise(2 + i % 3, 1.2 if eye else 3.0, sd + 13 * a, sd * 1.7 - 9 * a)
            d = np.sqrt(((xx - b['dx']) / b['rx']) ** 2 + ((yy - b['dy']) / b['ry']) ** 2)
            d = d * (1 + (.13 if eye else .42) * n) + (.015 if eye else .05) * noise(5, 1.0, sd + 5 * a, sd)
            r = eo(a / .55) * (1 + .05 * math.sin(5 * a + i)) if eye else .30 * eo(a / .32) + 3.6 * min(a / b['dur'], 1.6) ** 1.75
            layers.append((a, b, d, r, eye))
        first = max([0] + [k for k, (_, _, d, r, eye) in enumerate(layers) if not eye and float(d.max()) < r - .05])
        layers, c, dome = layers[first:], None, None
        for k, (a, b, d, r, eye) in enumerate(layers):
            px, py = np.zeros_like(X), np.zeros_like(X)
            for a2, b2, d2, r2, e2 in layers[k + 1:]:                                 # younger buds push older ones aside
                q = np.exp(-np.maximum(d2 - r2, 0) * (2.2 if e2 else 3.4)) * min(r2, .6) * (46 if e2 else 150) * max(0, 1 - .35 * a2)
                vx, vy = (xx - b2['dx']) / b2['rx'], (yy - b2['dy']) / b2['ry']
                v = np.sqrt(vx * vx + vy * vy) + .12
                px += q * vx / v * np.minimum(xx / 60, 1)
                py += q * vy / v
            grow = .40 + .60 * eo(a / 1.25) + .13 * a + .02 * pulse
            _, meta, _ = self.lib.get(b['k'])
            if eye:
                ex, ey, er = b['eye']
                sw, sh = meta['size'][0] * 2, meta['size'][1] * 2          # source size in asset pixels
                z = b['rx'] * 1.04 / (er * sw) * grow
                ax = X - px - b['dx']
                la = self.sample(b['k'], 0, ax + ex * sw * z if ex else np.abs(ax), Y - py - b['dy'] + (ey * sh - meta['anchor']) * z, z)
            else:
                la = self.sample(b['k'], int(a * FPS), X - px, Y - py - b['dy'], b['sc'] * grow) * b['gain']
            bump = np.sqrt(np.clip((r - d) / (.8 if eye else .5), 0, 1)) * (.75 if eye else 1)
            if c is None:
                c, dome = la, np.ones_like(bump)
                continue
            lum = la @ np.array([.2, .5, .3], np.float32)
            e = full(r - d) + (0 if eye else .10) * (cv2.GaussianBlur(lum, (0, 0), 5) - .35)
            pw = 3.2 / b['ry']
            m = sst(-pw, pw, e)
            c *= (1 - .86 * np.exp(-np.maximum(-e, 0) * (5. if eye else 7.)))[..., None]
            c += (la - c) * m[..., None]
            rim = np.exp(-((e - .018) / .020) ** 2) * m * min(1, .25 + 1.2 * math.exp(-a * .9))
            c += rim[..., None] * np.array(self.pal['la'], np.float32) * (.42 + .35 * pulse)
            mq = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)
            dome = dome * (1 - mq) * (1 - .5 * np.exp(-np.maximum(d - r, 0) * 5)) + mq * (bump + .25)
        return relight(c, full(dome), t, pulse, bar, ph, self.pal)
