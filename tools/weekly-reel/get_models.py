#!/usr/bin/env python3
"""Download the three model and font files the engine needs, and refuse any file whose SHA-256 differs.

Nothing that is downloaded is executed: two are neural-network weights and one is a typeface.
"""
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

DEST = os.environ.get('REEL_MODELS', os.path.expanduser('~/.cache/weekly-reel'))
ESRGAN = 'https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-ubuntu.zip'
# (address, SHA-256 of the download, {path inside the archive: (saved as, SHA-256)})
FILES = [
    ('https://github.com/isl-org/MiDaS/releases/download/v2_1/model-small.onnx',
     '2d8c6cb8f415229daf1eb041024208e2608c9f98e17c81cc7c6ecb449c56fd58', {None: ('model-small.onnx', None)}),
    (ESRGAN, 'e5aa6eb131234b87c0c51f82b89390f5e3e642b7b70f2b9bbe95b6a285a40c96', {
        'models/realesr-animevideov3-x2.bin': ('realesr-animevideov3-x2.bin', '548a36f9c3f4ab8da56cd3b13badf23968bee207b396dad14d04b830e5f2ab2d'),
        'models/realesr-animevideov3-x2.param': ('realesr-animevideov3-x2.param', 'b88ff4f00ebf019a7fdac17fdd45a7fd3665d37509efc5baf2e4da2e24420a04')}),
    ('https://raw.githubusercontent.com/google/fonts/main/ofl/climatecrisis/ClimateCrisis%5BYEAR%5D.ttf',
     '4b25279f80e420f9f09dbba13eb14d0beabfa013d17f74bad19cc9fdf4d55523', {None: ('ClimateCrisis.ttf', None)}),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    os.makedirs(DEST, exist_ok=True)
    for url, want, members in FILES:
        have = {n: open(f'{DEST}/{n}', 'rb').read() for n, _ in members.values() if os.path.exists(f'{DEST}/{n}')}
        if len(have) == len(members) and all(sha(have[n]) == (h or want) for n, h in members.values()):
            print('ok        ', ', '.join(have))
            continue
        data = urllib.request.urlopen(url, timeout=120).read()
        if sha(data) != want:
            sys.exit(f'STOPPED: {url}\n  expected {want}\n  received {sha(data)}\n  Nothing was saved. Do not change the expected value without reviewing the file.')
        for inner, (name, h) in members.items():
            b = data if inner is None else zipfile.ZipFile(io.BytesIO(data)).read(inner)
            if h and sha(b) != h:
                sys.exit(f'STOPPED: {inner} does not match its recorded SHA-256')
            with open(f'{DEST}/{name}', 'wb') as f:
                f.write(b)
            print('downloaded', name)
    print('Folder:', DEST)


if __name__ == '__main__':
    main()
