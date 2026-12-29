"""Find clean shots in a clip, measure their mirror line and flag art that a past Reel already used."""
import json
import os

import cv2
import numpy as np

from .assets import find_axis


def fingerprint(g):
    """64-bit perceptual hash of the centre square. It cannot be turned back into a picture."""
    h, w = g.shape[:2]
    m = min(h, w)
    s = g[(h - m) // 2:(h + m) // 2, (w - m) // 2:(w + m) // 2]
    d = cv2.dct(cv2.resize(cv2.cvtColor(s, cv2.COLOR_BGR2GRAY), (32, 32), interpolation=cv2.INTER_AREA).astype(np.float32))[:8, :8].ravel()
    return sum(1 << i for i, v in enumerate(d > np.median(d[1:])) if v)


def nearest(g, used):
    """Closest past art by differing bits, checking the picture and its mirror image."""
    best = (65, '')
    for f in (fingerprint(g), fingerprint(g[:, ::-1])):
        for u in used:
            best = min(best, (bin(f ^ int(u['hash'], 16)).count('1'), f'{u["reel"]}: {u["art"]}'))
    return best


def shots(path):
    """Split a clip at hard cuts and pick the sharpest, stillest frame of each shot."""
    c, prev, diff, sharp = cv2.VideoCapture(path), None, [], []
    while True:
        ok, g = c.read()
        if not ok:
            break
        s = cv2.resize(g, (96, int(96 * g.shape[0] / g.shape[1])), interpolation=cv2.INTER_AREA).astype(int)
        diff.append(0 if prev is None else np.abs(s - prev).mean())
        half = cv2.cvtColor(cv2.resize(g, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        sharp.append((s.mean(), cv2.Laplacian(half, cv2.CV_32F).var()))
        prev = s
    n, out = len(diff), []
    cut = [0] + [k for k in range(1, n) if diff[k] > 24 and diff[k] > 2.5 * np.median(diff[max(0, k - 8):k + 9])] + [n]
    for a, b in zip(cut, cut[1:]):
        if b - a >= 4:
            ks = [k for k in range(a + 1, b - 1) if sharp[k][0] > 25] or [(a + b) // 2]
            out.append((a, b, max(ks, key=lambda k: sharp[k][1] - 3 * diff[k])))
    return out


def scan(path, look, register):
    used = json.load(open(register)) if os.path.exists(register) else []
    name, c, tiles, lines = os.path.splitext(os.path.basename(path))[0], cv2.VideoCapture(path), [], []
    for a, b, k in shots(path):
        c.set(cv2.CAP_PROP_POS_FRAMES, k)
        ok, g = c.read()
        if not ok:
            continue
        bits, art = nearest(g, used)
        x, score = max((find_axis(g, v) for v in (.42, .47, .52, .57)), key=lambda z: z[1])
        flag = f'  POSSIBLE REPEAT of {art}' if bits <= 12 else ''
        lines.append(f'{name}  frame {k}  shot {a}-{b}  axis {x:.3f}  symmetry {score:.2f}{flag}')
        t = cv2.resize(g, (int(g.shape[1] * 300 / g.shape[0]), 300), interpolation=cv2.INTER_AREA)
        cv2.line(t, (int(x * t.shape[1]), 280), (int(x * t.shape[1]), 299), (0, 255, 0), 2)
        for col, w in (((0, 0, 0), 4), ((60, 60, 255) if flag else (0, 255, 255), 1)):
            cv2.putText(t, f'{k} [{a}-{b}]', (4, 18), 0, .5, col, w)
        tiles.append(t)
    cols = max(1, 1800 // tiles[0].shape[1])
    while len(tiles) % cols:
        tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
    for p in range(0, len(rows), 6):
        cv2.imwrite(f'{look}/{name}_{p // 6}.jpg', np.vstack(rows[p:p + 6]), [1, 86])
    return lines


def remember(cfg, register):
    """Add the art in a finished Reel to the register, as labels and hashes only."""
    used = [u for u in (json.load(open(register)) if os.path.exists(register) else []) if u['reel'] != cfg['name']]
    art = dict(cfg.get('assets', {}))
    if 'base' in cfg:
        art['base'] = cfg['base']
    art.update({f.get('label', f'face {i + 1}'): f for i, f in enumerate(cfg.get('faces', []))})
    for k, s in art.items():
        c = cv2.VideoCapture(cfg['clips'][s['clip']])
        for i in {s['frame'], s['frame'] + s.get('count', 1) // 2}:
            c.set(cv2.CAP_PROP_POS_FRAMES, i)
            ok, g = c.read()
            if ok:
                used.append(dict(reel=cfg['name'], art=k, hash=f'{fingerprint(g):016x}'))
    with open(register, 'w') as f:
        f.write('[\n' + ',\n'.join(json.dumps(u) for u in used) + '\n]\n')
    return len(used)
