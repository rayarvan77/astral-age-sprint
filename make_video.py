#!/usr/bin/env python3
"""Build the Astral Age Sprint pilot video from eight stills.

Each still becomes one six-second shot, animated with a slow
Ken Burns zoom (ffmpeg zoompan), then the eight shots are joined
and a synth-pad soundtrack is mixed underneath.

The stills are original images made for this entry with an image
generator, one per shot, all in a 1980s New Age space-magic style:
a hooded traveller in a violet cloak crosses a chrome-and-nebula
cosmos and is remembered by the final shot. The soundtrack is
synthesised here from plain sine waves - no recorded audio.

Usage: python3 make_video.py [--shots DIR] [--out video.mp4]
"""

import argparse
import os
import subprocess
import sys

# Shot order: opening, crystal, close-up, temple, orb, portal,
# floating island, return. The traveller opens the video and
# closes it, so the pilot goes somewhere and comes back.
SHOTS = [
    "shot-1-opening.webp",
    "shot-2-crystal.webp",
    "shot-3-face.webp",
    "shot-4-temple.webp",
    "shot-5-orb.webp",
    "shot-6-portal.webp",
    "shot-7-island.webp",
    "shot-8-return.webp",
]

SHOT_SECONDS = 6
WIDTH, HEIGHT = 1080, 1920
FPS = 30

# Five voices of an A-minor synth pad, low to high.
PAD_FREQUENCIES = [110.0, 220.0, 261.63, 329.63, 493.88]


def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run(cmd, check=True, **kw)


def shot_segment(shot_path, index, out_path):
    """One still, slowly zooming, for SHOT_SECONDS seconds."""
    frames = SHOT_SECONDS * FPS - 1
    if index % 2 == 0:
        # Zoom in: 1.0 -> 1.7 across the shot.
        zoom = f"1+0.7*on/{frames}"
    else:
        # Zoom out: 1.7 -> 1.0 across the shot.
        zoom = f"1.7-0.7*on/{frames}"
    vf = (
        "scale=2160:3840,"
        f"zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
        f":d=1:s={WIDTH}x{HEIGHT}:fps={FPS},format=yuv420p"
    )
    run([
        "ffmpeg", "-v", "error", "-y",
        "-loop", "1", "-framerate", str(FPS),
        "-t", str(SHOT_SECONDS), "-i", shot_path,
        "-vf", vf, "-frames:v", str(SHOT_SECONDS * FPS),
        "-c:v", "libx264", "-crf", "20", "-preset", "medium",
        "-an", out_path,
    ])


def synth_pad(total_seconds, out_path):
    """A slow synth pad from five sine voices, with reverb."""
    inputs = []
    for freq in PAD_FREQUENCIES:
        inputs += [
            "-f", "lavfi",
            "-i", f"sine=frequency={freq}:sample_rate=48000"
                   f":duration={total_seconds}",
        ]
    labels = "".join(f"[{n}]" for n in range(len(PAD_FREQUENCIES)))
    filt = (
        f"{labels}amix=inputs={len(PAD_FREQUENCIES)}:normalize=0,"
        "volume=0.22,tremolo=f=0.15:d=0.4,"
        "aecho=0.8:0.7:60:0.5,"
        "afade=t=in:st=0:d=3,"
        f"afade=t=out:st={total_seconds - 3}:d=3"
    )
    run([
        "ffmpeg", "-v", "error", "-y", *inputs,
        "-filter_complex", filt,
        "-t", str(total_seconds), "-c:a", "aac", "-b:a", "128k",
        out_path,
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="assets/shots")
    ap.add_argument("--out", default="video.mp4")
    ap.add_argument("--work", default=".build")
    args = ap.parse_args()

    for name in SHOTS:
        path = os.path.join(args.shots, name)
        if not os.path.exists(path):
            sys.exit(f"missing still: {path}")

    os.makedirs(args.work, exist_ok=True)
    total = SHOT_SECONDS * len(SHOTS)

    segments = []
    for i, name in enumerate(SHOTS):
        seg = os.path.join(args.work, f"seg-{i}.mp4")
        shot_segment(os.path.join(args.shots, name), i, seg)
        segments.append(seg)

    concat_list = os.path.join(args.work, "concat.txt")
    with open(concat_list, "w") as fh:
        for seg in segments:
            fh.write(f"file '{os.path.abspath(seg)}'\n")

    silent = os.path.join(args.work, "silent.mp4")
    run([
        "ffmpeg", "-v", "error", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_list,
        "-c", "copy", silent,
    ])

    pad = os.path.join(args.work, "pad.m4a")
    synth_pad(total, pad)

    run([
        "ffmpeg", "-v", "error", "-y",
        "-i", silent, "-i", pad,
        "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
        "-shortest", args.out,
    ])
    print("wrote", args.out, f"({total}s, {WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
