#!/usr/bin/env python3
"""Weekly Reel builder.  Usage: reel.py <command> <config.json> [options].  See README.md."""
import argparse
import glob
import hashlib
import importlib
import json
import math
import os
import subprocess
import sys
import time

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine.common import BT709, FPS, H, W, write_chunk  # noqa: E402

ENGINES = dict(portal=('mirror', 'Portal'), totem=('mirror', 'Totem'), liquid=('liquid', 'Liquid'))


def load(path, a):
    c = json.load(open(path))
    if 'bars' in c:
        c['frames'] = round(c['bars'] * 240 / c['bpm'] * FPS)
        c['bpm'] = c['bars'] * 240 * FPS / c['frames']        # nudged so the loop lands on a whole frame
    c['clips'] = {k: os.path.join(a.clips, v) for k, v in c['clips'].items()}
    c['work'] = os.path.abspath(a.work)
    for d in ('assets', 'chunks', 'out', 'look'):
        os.makedirs(f'{c["work"]}/{d}', exist_ok=True)
    return c


def chunk_dir(c):
    """Finished pieces are filed under a hash of the settings that shape the picture, so an edited Reel never reuses old frames."""
    look = {k: v for k, v in c.items() if k not in ('name', 'title', 'music', 'cover', 'work', 'clips')}
    d = f'{c["work"]}/chunks/{c["name"]}-{hashlib.sha256(json.dumps(look, sort_keys=True).encode()).hexdigest()[:8]}'
    os.makedirs(d, exist_ok=True)
    return d


def engine(c):
    mod, cls = ENGINES[c['style']]
    return getattr(importlib.import_module('engine.' + mod), cls)(c, c['work'])


def fan_out(command, a, jobs):
    """Run this script again as `jobs` workers that share the remaining work."""
    args = [command, a.target[0], '--clips', a.clips, '--work', a.work]
    ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), *args, '--worker', f'{i}/{jobs}']) for i in range(jobs)]
    if any([p.wait() for p in ps]):
        raise SystemExit('A worker failed')


def cmd_scan(a):
    """List clean shots of every clip on contact sheets."""
    from engine.scan import scan
    os.makedirs(a.work + '/look', exist_ok=True)
    for f in a.target:
        print(*scan(f, a.work + '/look', a.used), sep='\n')


def cmd_assets(a):
    from engine.assets import Upscaler, build
    c = load(a.target[0], a)
    if not a.worker:
        fan_out('assets', a, min(a.jobs, len(c.get('assets', {})) or 1))
        return
    i, n = map(int, a.worker.split('/'))
    up = Upscaler(1)
    for k, s in list(c.get('assets', {}).items())[i::n]:
        build(k, s, c['clips'], c['work'], up)


def sheet(tiles, cols, path):
    while len(tiles) % cols:
        tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(path, np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]), [1, 90])


def cmd_preview(a):
    c = load(a.target[0], a)
    e, tiles = engine(c), []
    at = [float(x) for x in a.at.split(',')] if a.at else np.linspace(0, c['frames'] / FPS, a.shots, endpoint=False)
    t0 = time.time()
    for t in at:
        g = cv2.resize(e.render(float(t)), None, fx=.22, fy=.22, interpolation=cv2.INTER_AREA)
        cv2.putText(g, f'{t:.1f}s', (6, 18), 0, .5, (0, 0, 0), 3)
        cv2.putText(g, f'{t:.1f}s', (6, 18), 0, .5, (255, 255, 255), 1)
        tiles.append(g)
    sheet(tiles, 8, f'{c["work"]}/look/{c["name"]}_preview.jpg')
    print(f'{c["name"]}: {c["frames"]} frames at {c["bpm"]:.2f} BPM, {(time.time() - t0) / len(tiles):.2f} s per frame')


def cmd_render(a):
    c = load(a.target[0], a)
    n, d = max(8, c['frames'] // 60), chunk_dir(c)
    edges = np.linspace(0, c['frames'], n + 1).astype(int)
    if not a.worker:
        for p in glob.glob(f'{d}/*.lock'):                    # left over from a render that was interrupted
            if not os.path.exists(p[:-5] + '.mp4'):
                os.remove(p)
        fan_out('render', a, a.jobs)
        print(f'{c["name"]}: {len(glob.glob(d + "/" + "[0-9]" * 5 + ".mp4"))}/{n} pieces')
        return
    e = None
    for i0, i1 in zip(edges, edges[1:]):
        try:
            os.close(os.open(f'{d}/{i0:05d}.lock', os.O_CREAT | os.O_EXCL))
        except FileExistsError:
            continue
        e = e or engine(c)
        write_chunk(e, i0, i1, f'{d}/{i0:05d}.part.mp4')
        os.rename(f'{d}/{i0:05d}.part.mp4', f'{d}/{i0:05d}.mp4')


def cmd_music(a):
    from engine.music import soundtrack
    c = load(a.target[0], a)
    print(soundtrack(c, a.clips, f'{c["work"]}/out/{c["name"]}.wav'))


def cmd_join(a):
    c = load(a.target[0], a)
    base, d = f'{c["work"]}/out/{c["name"]}', chunk_dir(c)
    parts, lst = sorted(glob.glob(d + '/' + '[0-9]' * 5 + '.mp4')), d + '/list.txt'
    if len(parts) != max(8, c['frames'] // 60):
        raise SystemExit('Some pieces are missing. Run `render` again.')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', base + '.wav', '-map', '0:v', '-map', '1:a',
                           '-r', str(FPS), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '20M', '-bufsize', '40M', '-profile:v', 'high',
                           '-g', '60', *BT709, '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f'{c["frames"] / FPS:.5f}', '-movflags', '+faststart', base + '.mp4'])
    print(base + '.mp4')


def cmd_check(a):
    from engine.check import check
    c = load(a.target[0], a)
    ok, report = check(f'{c["work"]}/out/{c["name"]}.mp4', c['frames'], c['bpm'], f'{c["work"]}/look/{c["name"]}_final.jpg')
    print(report)
    raise SystemExit(0 if ok else 1)


def cmd_cover(a):
    from engine.cover import cover
    c = load(a.target[0], a)
    print(cover(engine(c) if 'style' in c else None, c, f'{c["work"]}/out/{c["name"]}_cover.jpg'))


def cmd_remember(a):
    """Record this Reel's art in the register so later scans flag repeats."""
    from engine.scan import remember
    print(remember(load(a.target[0], a), a.used), 'fingerprints in', a.used)


def cmd_all(a):
    for f in (cmd_assets, cmd_render, cmd_music, cmd_join, cmd_cover, cmd_check):
        f(a)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=[k[4:] for k in dict(globals()) if k.startswith('cmd_')])
    p.add_argument('target', nargs='+', help='config file, or clips for `scan`')
    p.add_argument('--clips', default='.', help='folder that holds the clips and songs named in the config')
    p.add_argument('--work', default='work', help='folder for assets, chunks and finished files')
    p.add_argument('--used', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'used-art.json'))
    p.add_argument('--jobs', type=int, default=os.cpu_count())
    p.add_argument('--shots', type=int, default=16)
    p.add_argument('--at', help='preview these seconds, comma separated')
    p.add_argument('--worker', help=argparse.SUPPRESS)
    a = p.parse_args()
    globals()['cmd_' + a.command](a)
