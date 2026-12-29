# Weekly Reel

Turns moments from your own clips into one finished Instagram Reel: 1080x1920, 30 fps, seamless loop, soundtrack, matching cover. It runs on an ordinary computer with no graphics card and no paid service.

It makes drafts. You watch each one and post it yourself.

## The weekly loop

**You (about 5 minutes)**

1. Start a Claude Code session on this repository.
2. Attach 2 to 5 clips. Optional: attach one of your own songs.
3. Say: *"Make this week's Reel with tools/weekly-reel."* Add a style, a palette or a title if you want one.
4. Watch the draft and the cover. Say what to change, or post it.

**Claude (follow in order)**

1. Set up once per session (see below).
2. `scan` the clips. Skip anything marked `POSSIBLE REPEAT`, real people, brand logos and characters that belong to someone else. Dragons are retired.
3. Copy a file in `reels/`, rename it, and pick the shots. Choose a style and palette that last week's Reel did not use.
4. `assets`, then `preview`. Look at the sheet and fix framing before rendering. Act on any `NOTE` about a flashing source: Beatleap clips have flashes baked in.
5. `all`. Every line of `check` must say PASS.
6. Watch the frames in `work/look/`, then send the video, the cover and a caption. Remind the owner to turn on Instagram's AI label.
7. `remember`, then commit the config and `used-art.json`. Never commit media.

## Setup

Python 3.12 to 3.14 and `ffmpeg` are required.

```bash
cd tools/weekly-reel
python3 -m venv ~/.venvs/weekly-reel && . ~/.venvs/weekly-reel/bin/activate
pip install --require-hashes --only-binary :all: -r requirements.txt
python get_models.py
```

Packages install only if their hashes match. `get_models.py` fetches three data files and stops if a SHA-256 differs.

## Commands

```bash
python reel.py scan clips/*.mp4                          # contact sheets, mirror lines, repeat warnings
python reel.py assets  reels/NAME.json --clips clips     # cut, mirror, sharpen (slowest step)
python reel.py preview reels/NAME.json --clips clips     # contact sheet in work/look
python reel.py all     reels/NAME.json --clips clips     # everything, then the checks
python reel.py remember reels/NAME.json --clips clips    # log the art as used
```

`render`, `music`, `join`, `cover` and `check` also run on their own. `render` picks up where it stopped, and starts afresh when you change a setting that affects the picture.

## Styles

| Style | What it does | Example | Shots needed |
|---|---|---|---|
| `portal` | Endless zoom. Each face opens inside the last one's mouth or eye | `reels/mouth-to-mouth.json` | One per 4 beats (12 for 12 bars) |
| `totem` | Faces and eyes bud out of one another in a mirrored stack | `reels/everything-is-watching.json` | 8 to 12 |
| `liquid` | A carved bed crawls and changes colour while faces push up through it | `reels/bass-idol.json` | 1 bed and 2 or 3 faces |

## Settings

Fractions run from 0 to 1 across the source frame, so 0.5 is the middle.

| Setting | Meaning |
|---|---|
| `bars`, `bpm` | Length. 12 bars at 130 BPM is 22 seconds |
| `palette` | `violet`, `acid`, `inferno`, `candy`, `toxic`. For `liquid`: `clash`, `idol` |
| `frame`, `count` | First frame and how many to use. A range that crosses a cut is refused |
| `axis`, `side` | Mirror line, and which side to keep (1 right, -1 left). The line is fine-tuned unless `exact` is true |
| `anchor` | Height of the mouth, eye or face centre |
| `opening` | Half-width and half-height of the mouth the next face comes out of (`portal`) |
| `scale`, `eye` | Size on screen, and an eye's offset from the axis, height and radius (`totem`) |
| `oval`, `zoom`, `at`, `from`, `to` | Reveal shape, size, screen height and beats (`liquid`) |
| `cover` | `at` is the second to use, `y` the height of the title |

### Using your own song

```json
"music": {"song": "my-song.mp3", "bpm": 130.0, "downbeat": 0.468, "start_bar": 0}
```

`downbeat` is the time in seconds of the first beat. Set the Reel's `bpm` within 4% of the song's. Without a song, `"voice"` picks original synthesised techno: `totem`, `maw`, `gaze` or `idol`.

Use only songs you hold the rights to. For AI-made songs, commercial rights usually depend on the plan you had when you made them.

## What `check` tests

Frame count and format, the loop join, sudden jumps, the strength of the beat pulse, flicker, loudness and peak level. The flicker test counts areas that flash more than three times in a second and fails above 25% of the picture. It is an approximation of the photosensitivity guideline and **not a certified test**.

## Limits

- Repeat warnings compare picture fingerprints. A crop, a zoom or a different moment of the same clip can slip past, so look at the sheet too.
- Rendering took 3 to 5 minutes per Reel on 4 processor cores. Sharpening a new set of shots took 5 to 10 minutes.
- This repository is public. `.gitignore` blocks media files here. Keep clips, songs and finished Reels elsewhere.

## Credits

[MiDaS](https://github.com/isl-org/MiDaS) for depth, [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) through [ncnn](https://github.com/Tencent/ncnn) for sharpening, and the [Climate Crisis](https://github.com/dancoull/ClimateCrisis) typeface (SIL Open Font License 1.1).
