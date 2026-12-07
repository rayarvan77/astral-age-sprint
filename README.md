# Astral Age Sprint: One Minute of Star Magic

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![make.fun rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/rayarvan77/astral-age-sprint/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![make.fun reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/rayarvan77/astral-age-sprint/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 48-second vertical pilot for an 80s New Age space magic fantasy series,
made for the [Astral Age Sprint bounty on make.fun](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

A hooded traveller in a violet cloak crosses a cosmos of nebulae, chrome
geometry and glowing sigils — opening on a chrome dune beneath a violet
sky, and remembered by the final shot as the traveller holds a small
crystal up to a golden sigil at dawn. Everything in the video is original:
the stills were generated for this entry, and the soundtrack is a synth
pad synthesised from plain sine waves. No real people, no borrowed clips,
art, music, logos or characters.

## Files

- `video.mp4` — the pilot: 1080×1920 vertical, H.264 + AAC, 48 seconds.
- `keyframes.jpg` — the sheet of 8 stills the judge sees, made from
  `video.mp4` with the exact commands in the competition rules.
- `make_video.py` — the program that made the video: it animates the
  eight stills in `assets/shots/` with a slow Ken Burns zoom, joins
  them, and mixes the synth-pad soundtrack underneath.
- `assets/shots/` — the eight original stills, one per shot.
- `main.py` — the entrypoint: copies `keyframes.jpg` to
  `/output/entry.png` and prints that path.

## Rebuild the video

```sh
python3 make_video.py --shots assets/shots --out video.mp4
```

Requires ffmpeg on your machine. The keyframe sheet is rebuilt with
the commands from the competition rules (see `make_video.py` notes
and the kit's `RULES.txt`).

## License

MIT — see [LICENSE](LICENSE).
