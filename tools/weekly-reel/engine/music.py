"""Soundtrack: fit one of your own songs to the loop, or synthesise original techno (no samples)."""
import re
import subprocess
import wave

import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000
VOICES = dict(      # root note in Hz, 16-step line, steps that sound, resonance, filter sweep, chords
    totem=(41.2, [0, 0, 12, 0, 3, 0, 12, 10, 0, 0, 15, 12, 3, 0, 7, 10], (0, 2, 3, 5, 6, 8, 10, 11, 13, 14), 7.5, 1500,
           [[0, 3, 7, 10, 14], [0, 3, 8, 10, 15], [-2, 3, 7, 10, 14], [0, 1, 5, 8, 12]]),
    maw=(36.71, [0, 12, 0, 13, 0, 0, 12, 1, 0, 15, 0, 13, 6, 0, 12, 1], (0, 1, 3, 4, 6, 7, 9, 10, 12, 14, 15), 8.5, 1900,
         [[0, 1, 7, 13], [0, 3, 6, 13], [0, 1, 7, 15]]),
    gaze=(46.25, [0, 7, 12, 3, 0, 10, 12, 15, 0, 7, 14, 3, 10, 0, 12, 7], (0, 2, 3, 5, 6, 8, 11, 13, 14), 6., 1700,
          [[0, 3, 7, 10, 14], [-4, 3, 8, 12, 15], [-2, 2, 5, 10, 14], [0, 3, 7, 12, 17]]),
    idol=(34.65, [0, 0, 7, 0, 0, 12, 0, 1, 0, 0, 8, 0, 7, 0, 12, 0], (0, 3, 6, 8, 11, 14), 4., 800,
          [[0, 7, 12, 13, 19], [-4, 3, 8, 12, 15], [0, 1, 7, 12, 20], [-2, 5, 7, 10, 17]]),
)


def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)


_kernel = None


def svf(x, fc, q):
    """Low-pass filter whose cutoff moves on every sample."""
    global _kernel
    if _kernel is None:
        import numba

        @numba.njit(cache=False)
        def run(x, fc, q):
            y, a, b, k = np.zeros_like(x), 0., 0., 1 / q
            for i in range(len(x)):
                g = np.tan(np.pi * min(fc[i], 20000) / 48000)
                v3 = x[i] - b
                v1 = (a + g * v3) / (1 + g * (g + k))
                v2 = b + g * v1
                a, b = 2 * v1 - a, 2 * v2 - b
                y[i] = v2
            return y
        _kernel = run
    return _kernel(x.astype(np.float64), fc.astype(np.float64), q)


def saw(f, n, ph=0.):
    p, o = np.cumsum(np.broadcast_to(f, (n,)) / SR) + ph, np.zeros(n)
    for k in range(1, int(min(40, 18000 // np.max(f))) + 1):
        o += np.sin(2 * np.pi * k * p) / k
    return o * .6


def limit(o, ceiling=.84):
    """Look-ahead limiter that wraps round, so it stays silent about the loop point."""
    g = np.minimum(1, ceiling / np.maximum(maximum_filter1d(np.abs(o).max(0), 481, mode='wrap'), 1e-6))
    return o * uniform_filter1d(g, 481, mode='wrap') * .98


def synth(voice, seconds, bars, seed=1):
    root, seq, steps, res, sweep, chords = VOICES[voice]
    r = np.random.default_rng(seed)
    beat = seconds / bars / 4
    st, N = beat / 4, int(round(seconds * SR))
    K = np.zeros(2 * N + SR * 4)                      # two passes are written and the second is kept, so tails wrap round
    L, R, nb = K.copy(), K.copy(), 2 * bars

    def add(b, x, at, g):
        i = int(at * SR)
        x = x[:max(0, len(b) - i)]
        b[i:i + len(x)] += x * g
    t = np.arange(int(.42 * SR)) / SR
    kick = np.tanh(np.sin(2 * np.pi * (46 * t + 5 * (1 - np.exp(-38 * t)) + 1.43 * (1 - np.exp(-220 * t)))) * np.exp(-t * 8.5) * 2.4) * .9
    kick[-400:] *= np.linspace(1, 0, 400)
    hat = lambda d, lo: hp(r.normal(size=int(.3 * SR)), lo) * np.exp(-np.arange(int(.3 * SR)) / SR / d)
    closed, opened, tt = hat(.018, 8500), hat(.085, 7200), np.arange(int(.35 * SR)) / SR
    clap = bp(r.normal(size=len(tt)), 900, 5200) * (np.exp(-tt * 24) + .7 * (np.exp(-np.abs(tt - .012) * 400) + np.exp(-np.abs(tt - .024) * 400)))
    for bar in range(nb):
        q = bar % bars
        drop, brk = q >= bars // 2, q == bars // 2 - 1
        for s in range(16):
            at = (bar * 4 + s / 4) * beat
            if s % 4 == 0 and not (brk and s >= 8):
                add(K, kick, at, 1.)
            if s % 4 == 2:
                add(L, opened, at, .17), add(R, opened, at + .0006, .17)
            if drop or q >= 2:
                g, p = .07 * (.6 + .1 * ((s * 7) % 5)), .5 + .35 * np.sin(s * 1.7)
                add(L, closed, at + .004 * (s % 2), g * (1 - p) * 2), add(R, closed, at + .004 * (s % 2), g * p * 2)
            if s in (4, 12) and (drop or q >= 4):
                add(L, clap, at, .30), add(R, clap, at + .0008, .30)
            if bar % 4 == 3 and s >= 12:
                add(L, clap, at, .10 + .05 * (s - 12)), add(R, clap, at, .10 + .05 * (s - 12))
    room = lp(r.normal(size=SR // 2) * np.exp(-np.arange(SR // 2) / SR * 7), 130)
    rumble = fftconvolve(K, room)[:len(K)]
    rumble, sub = lp(np.tanh(rumble / np.abs(rumble).max() * 3), 105) * .42, np.zeros_like(K)
    x = np.sin(2 * np.pi * root * np.arange(int(st * SR)) / SR)
    x *= np.minimum(1, np.arange(len(x)) / 300) * np.minimum(1, np.arange(len(x))[::-1] / 500)
    for i in range(nb * 16):
        if i % 4:
            add(sub, x, i * st, .33)
    duck, d = np.ones_like(K), int(beat * SR)
    shape = 1 - .88 * np.exp(-np.arange(d) / SR * 11)
    for b in range(nb * 4):
        i = int(b * beat * SR)
        duck[i:i + d] = shape[:len(duck[i:i + d])]
    ns, cur = int(st * SR), root * 2
    f, amp, fc = np.full(len(K), root), np.zeros(len(K)), np.full(len(K), 200.)
    g = np.arange(ns) / SR
    for i in range(nb * 16):
        j, tgt, acc = int(i * st * SR), root * 2 * 2 ** (seq[i % 16] / 12), 1.4 if i % 16 in (3, 6, 11, 14) else 1
        f[j:j + ns], cur = tgt + (cur - tgt) * np.exp(-g * 70), tgt
        base = 170 + sweep * (.5 - .5 * np.cos(2 * np.pi * ((i / 16) % bars) / bars)) ** 1.5
        amp[j:j + ns] = (i % 16 in steps) * acc * np.exp(-g * 9) * np.minimum(1, g * SR / 120)
        fc[j:j + ns] = base * (1 + 3.2 * acc * np.exp(-g * 20))
    line = np.tanh(svf(saw(f, len(f)), fc, res) * amp * 1.9) * .30
    dl, aL, aR = int(3 * st * SR), line.copy(), line.copy()
    aL[dl:] += .34 * line[:-dl]
    aR[2 * dl:] += .26 * line[:-2 * dl]
    cb = 4 if bars % 4 == 0 else bars
    cl, fa, PL, PR = int(round(cb * 4 * beat * SR)), int(.35 * SR), np.zeros_like(K), np.zeros_like(K)
    x = np.arange(cl + fa)
    env = np.sin(np.minimum(1, x / fa) * np.minimum(1, (cl + fa - x) / fa) * np.pi / 2)
    for c in range(nb // cb):
        for v, no in enumerate(chords[(c % (bars // cb)) % len(chords)]):
            for side, det in ((PL, -.004 - .001 * v), (PR, .004 + .0013 * v)):
                add(side, saw(root * 4 * 2 ** (no / 12) * (1 + det), len(x), r.random()) * env, c * cl / SR, .06)
    x = np.arange(len(K)) / SR
    lfo = 420 + sweep * (.5 - .5 * np.cos(2 * np.pi * x / seconds)) ** 1.3 + 140 * np.sin(np.pi * x / beat)
    PL, PR, tt = svf(PL, lfo, 1.1), svf(PR, lfo * 1.05, 1.1), np.arange(int(.6 * SR)) / SR
    for i in range(nb * 16):
        if i % 16 in (1, 4, 7, 9, 12, 15) and (i // 16) % bars >= 4:
            ch = chords[(i // (16 * cb)) % (bars // cb) % len(chords)]
            fr = root * 16 * 2 ** (ch[(i * 3) % len(ch)] / 12)
            b, p = np.sin(2 * np.pi * fr * tt + 1.7 * np.exp(-tt * 9) * np.sin(2 * np.pi * fr * 2.756 * tt)) * np.exp(-tt * 7), .5 + .45 * np.sin(i * 2.1)
            for k in range(3):
                q = p if k % 2 else 1 - p
                add(L, b, (i + k * 3) * st, .10 * .5 ** k * q), add(R, b, (i + k * 3) * st, .10 * .5 ** k * (1 - q))
    for pas in range(2):
        for at in (bars // 2, bars):
            u = np.arange(int(8 * beat * SR)) / int(8 * beat * SR)
            y = svf(r.normal(size=len(u)), 300 + 7500 * u ** 2.2, 2.5) * u ** 2
            add(L, y, (pas * bars + at - 2) * 4 * beat, .13), add(R, np.roll(y, 300), (pas * bars + at - 2) * 4 * beat, .13)
            y = hp(r.normal(size=int(1.8 * SR)), 3500) * np.exp(-np.arange(int(1.8 * SR)) / SR * 2.6)
            add(L, y, (pas * bars + at) % nb * 4 * beat, .16), add(R, np.roll(y, 777), (pas * bars + at) % nb * 4 * beat, .16)
    verb = hp(r.normal(size=(2, int(2.2 * SR))) * np.exp(-np.arange(int(2.2 * SR)) / SR * 2.6), 260)
    verb /= np.sqrt((verb ** 2).sum(1, keepdims=True))
    low, out = (rumble + sub) * duck + K * .92, []
    for a, p, d, v in ((aL, PL, L, verb[0]), (aR, PR, R, verb[1])):
        m = a * .9 + p * 1.5 + d
        out.append((m + fftconvolve(m, v)[:len(K)] * .16) * (.35 + .65 * duck) + low)
    o = np.stack(out)[:, N:2 * N]
    pos = np.arange(N) / N
    o *= np.interp(pos, [0, .02, .24, .26, .44, .495, .505, .98, 1], [.80, .72, .74, .86, .86, .62, 1, 1, .80])
    lo = lp(o, 140)
    return lo * .50 + hp(o - lo, 30) * 1.55            # phone speakers have no low bass, so the groove sits higher


def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).T.astype(np.float64)


def fit_song(path, bpm, downbeat, seconds, bars, start_bar=0, low_db=-7., high_db=3.):
    """Cut whole bars from a song, match the tempo by resampling (within 4%) and hide the join."""
    x, stretch = decode(path), (bars * 240 / bpm) / seconds
    if abs(stretch - 1) > .04:
        raise SystemExit(f'Song at {bpm} BPM is {stretch - 1:+.1%} away from this Reel. Set the Reel "bpm" to {bpm} instead.')
    N, a = int(round(seconds * SR)), downbeat + start_bar * 240 / bpm
    f = int(.018 * SR)
    pos = a * SR + (np.arange(-f, N)) * stretch
    if pos[-1] > x.shape[1]:
        raise SystemExit(f'The song ends before {bars} bars from bar {start_bar}')
    y = np.stack([np.interp(np.maximum(pos, 0), np.arange(x.shape[1]), c) for c in x])
    lead, o = y[:, :f], y[:, f:].copy()
    k = np.linspace(0, np.pi / 2, f)
    o[:, -f:] = o[:, -f:] * np.cos(k) + lead * np.sin(k)     # the last 18 ms slide into the sound just before the first beat
    lo = lp(o, 150)
    hi = hp(o, 3500)
    return hp(lo, 32) * 10 ** (low_db / 20) + (o - lo) + hi * (10 ** (high_db / 20) - 1)


def loudness(path):
    log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log)[-1])


def save(o, path):
    w = wave.open(path, 'wb')
    w.setnchannels(2), w.setsampwidth(2), w.setframerate(SR)
    w.writeframes((np.clip(o, -1, 1).T * 32767).astype('<i2').tobytes())
    w.close()


def soundtrack(cfg, clips, path, target=-12.):
    m, s = cfg.get('music', {}), cfg['frames'] / 30
    if 'song' in m:
        o = fit_song(f'{clips}/{m["song"]}', m['bpm'], m['downbeat'], s, cfg['bars'], m.get('start_bar', 0), m.get('low_db', -7.), m.get('high_db', 3.))
        what = m['song']
    else:
        what = m.get('voice', 'totem')
        o = synth(what, s, cfg['bars'], m.get('seed', 1))
    o *= .155 / np.sqrt((o ** 2).mean())
    gain = 1.
    for _ in range(5):                                       # settle on the target loudness after limiting
        save(limit(np.tanh(o * gain * 1.1) / 1.1), path)
        d = target - loudness(path)
        if abs(d) < .3:
            break
        gain *= 10 ** (d / 20)
    return f'{path}: {what}, {s:.2f} s, {loudness(path):.1f} LUFS'
