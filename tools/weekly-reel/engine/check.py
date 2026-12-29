"""Pass/fail checks on a finished Reel. The flicker test approximates the 3-flashes-per-second guideline; it is not certified."""
import re
import subprocess

import cv2
import numpy as np


def flashing(x, th, dark):
    """Largest share of the picture with more than three flashes in any one second."""
    ex, di, turn = x[0].copy(), np.zeros(x[0].shape, int), np.zeros(x.shape, bool)
    for i in range(1, len(x)):
        lo = np.minimum(x[i], ex) < dark
        up, dn = (x[i] - ex >= th) & lo, (ex - x[i] >= th) & lo
        turn[i] = (up & (di <= 0)) | (dn & (di >= 0))
        mv = up | dn | ((di > 0) & (x[i] > ex)) | ((di < 0) & (x[i] < ex))
        ex, di = np.where(mv, x[i], ex), np.where(up, 1, np.where(dn, -1, di))
    c = np.cumsum(turn, 0)
    c[30:] = c[30:] - c[:-30].copy()
    return float((c > 6).mean((1, 2)).max())


def steps(grey):
    """Mean change from each frame to the next. The last entry is the loop join, last frame to first."""
    return np.array([np.abs(p - q).mean() for p, q in zip(grey, grey[1:] + grey[:1])])


def jumps(step, beat):
    """Each step against what is normal there: its neighbours, or the same moment of the beats around it.

    The picture swells on every beat, so a beat must be compared with other beats, not with the quiet between them.
    """
    n = len(step)
    near = np.array([np.median(np.take(step, range(i - 4, i + 5), mode='wrap')) for i in range(n)])
    same = np.array([np.median([max(np.take(step, round(i + m * beat) + d, mode='wrap') for d in (-1, 0, 1)) for m in (-3, -2, -1, 1, 2, 3)]) for i in range(n)])
    return step / np.maximum(np.maximum(near, same), 2)


def check(path, frames, bpm, sheet, limit=.25):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'scale=234:416:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
    a = np.frombuffer(raw.stdout, np.uint8).reshape(-1, 416, 234, 3)
    grey = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.int16) for f in a]
    beat = 1800 / bpm
    step = steps(grey)
    jump, phase = jumps(step, beat), (np.arange(len(step)) + .5) % beat
    surge = max(step[(phase >= k) & (phase < k + 1)].mean() for k in range(int(beat))) / np.median(step)
    lin = np.stack([cv2.resize((f / 255.) ** 2.2, (39, 69), interpolation=cv2.INTER_AREA) for f in a])
    b, g, r = lin[..., 0], lin[..., 1], lin[..., 2]
    lum = flashing(b * .0722 + g * .7152 + r * .2126, .1, .8)
    red = flashing(np.maximum(0, r - g - b) * 320 * (r / (lin.sum(-1) + 1e-6) >= .8), 20, 1e9)
    log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    lufs, peak = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', log)[-1])
    info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip()
    tests = [('frames', len(a) == frames, f'{len(a)} of {frames}'), ('format', info == '1080,1920,30/1', info),
             ('loop join', jump[-1] < 1.6, f'{jump[-1]:.2f}x the usual step'),
             ('sudden jumps', jump[:-1].max() < 1.8, f'worst {jump[:-1].max():.2f}x at frame {int(jump[:-1].argmax()) + 1}'),
             ('beat pulse', surge < 3, f'{surge:.2f}x the median step'),
             ('flicker, brightness', lum < limit, f'{lum:.1%} of the picture'), ('flicker, red', red < limit, f'{red:.1%} of the picture'),
             ('loudness', -15 < lufs < -10, f'{lufs} LUFS'), ('peak', peak < -.3, f'{peak} dBFS')]
    k = np.linspace(0, len(a) - 1, 20).astype(int)
    cv2.imwrite(sheet, np.vstack([np.hstack(a[k[:10]]), np.hstack(a[k[10:]])]), [1, 88])
    return all(t[1] for t in tests), '\n'.join(f'{"PASS" if ok else "FAIL"}  {n}: {v}' for n, ok, v in tests) + f'\nmotion: median step {np.median(step):.1f}'
