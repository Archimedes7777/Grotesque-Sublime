"""Cover image: the title as wet, melted relief lit in the Reel's own colours."""
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from .common import H, MODELS, PALETTES, W, fbm, sst

FONT = f'{MODELS}/ClimateCrisis.ttf'


def lettering(lines, width, melt):
    """White-on-black title. Every line is set to the same width; the second and later lines follow close below."""
    im, y = Image.new('L', (W, H)), 0
    d, rows = ImageDraw.Draw(im), []
    for s in lines:
        size = 40
        for size in range(420, 40, -4):
            f = ImageFont.truetype(FONT, size)
            f.set_variation_by_axes([melt])
            b = d.textbbox((0, 0), s, font=f)
            if b[2] - b[0] <= width and b[3] - b[1] <= 330:
                break
        rows.append((s, f, b))
    for s, f, b in rows:
        d.text(((W - (b[2] - b[0])) / 2 - b[0], y - b[1]), s, 255, font=f)
        y += b[3] - b[1] + 26
    return np.asarray(im, np.float32) / 255, y - 26


def title(img, lines, pal, y, width=900, melt=2008, seed=3):
    """Emboss the title on a 1080x1920 picture with its middle at height y."""
    a, th = lettering(lines, width, melt)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n1, n2 = (cv2.resize(fbm(seed + i)[:256, :256], (W, H), interpolation=cv2.INTER_CUBIC) for i in (0, 1))
    top = y - th / 2
    a = cv2.remap(a, xx + 9 * n1, yy - top + 11 * n2, cv2.INTER_LINEAR)
    m = sst(.35, .65, cv2.GaussianBlur(a, (0, 0), 2.2))
    inside = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)
    outside = cv2.distanceTransform((m <= .5).astype(np.uint8), cv2.DIST_L2, 5)
    art = img.astype(np.float32) / 255
    grain = cv2.GaussianBlur(art @ np.array([.13, .58, .29], np.float32), (0, 0), 2)
    dome = np.sqrt(np.clip(1 - (1 - np.clip(inside / 34, 0, 1)) ** 2, 0, 1)) * 30
    hd = cv2.GaussianBlur(dome, (0, 0), 2.5) + 5 * grain
    gx, gy = cv2.Sobel(hd, 5, 1, 0, ksize=3) / 8, cv2.Sobel(hd, 5, 0, 1, ksize=3) / 8
    nz = 1 / np.sqrt(gx * gx + gy * gy + 1)
    v = np.array([-.42, -.72, .60])
    v /= np.linalg.norm(v)
    hv = v + [0, 0, 1]
    hv /= np.linalg.norm(hv)
    dif = np.clip((-gx * v[0] - gy * v[1] + v[2]) * nz, 0, 1)
    sp = np.clip((-gx * hv[0] - gy * hv[1] + hv[2]) * nz, 0, 1) ** 36
    v2 = np.array([.6, .7, .38])
    rim = np.clip((-gx * v2[0] - gy * v2[1] + v2[2]) * nz, 0, 1) ** 2
    fall = np.clip((yy - top) / th, 0, 1)
    tone = np.clip(.52 + .40 * dif + .12 * (grain - .4) - .16 * fall, 0, 1)
    face = pal['warm'][(tone * 255).astype(np.int32)] * (.45 + .75 * dif)[..., None]
    face += (rim * .55)[..., None] * np.array(pal['lb'], np.float32) + (sp * .9)[..., None]
    # a dark moat and a soft shadow keep the letters readable at thumbnail size
    shadow = cv2.GaussianBlur((outside < 26).astype(np.float32), (0, 0), 16)
    shadow = np.maximum(shadow * .88, cv2.warpAffine(shadow, np.float32([[1, 0, 10], [0, 1, 26]]), (W, H)) * .7)
    band = np.exp(-((yy - y) / (th * .85)) ** 4) * .38
    out = art * (1 - band)[..., None] * (1 - shadow)[..., None]
    glow = np.exp(-np.maximum(outside - 9, 0) / 7) * (outside > 9)
    out += glow[..., None] * np.array(pal['la'], np.float32) * .20
    out = out * (1 - m[..., None]) + face * m[..., None]
    bloom = cv2.GaussianBlur(np.clip(out - .75, 0, 1), (0, 0), 14)
    return (np.clip(out + bloom * .6, 0, 1) * 255 + .5).astype(np.uint8)


def cover(engine, cfg, path):
    c = cfg.get('cover', {})
    at = c.get('at', cfg['frames'] / 60)
    if engine is not None:
        g = engine.render(at)
    else:                                        # a Reel that is already finished
        v = cv2.VideoCapture(cfg['clips'][c['clip']])
        v.set(cv2.CAP_PROP_POS_FRAMES, int(at * 30))
        g = v.read()[1]
    pal = PALETTES[c.get('palette', cfg.get('palette', 'violet'))]
    o = title(g, cfg.get('title', ['BOB', 'FRAPPLES']), pal, c.get('y', .665) * H, c.get('width', 900), c.get('melt', 2008))
    cv2.imwrite(path, o, [cv2.IMWRITE_JPEG_QUALITY, 95])
    return f'{path} ({os.path.getsize(path) // 1024} KB)'
