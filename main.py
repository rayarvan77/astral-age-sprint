"""Hand in the Astral Age Sprint keyframe sheet.

This entry's program is small on purpose: the video was already
made on the builder's machine by make_video.py, and its sheet of
eight stills, keyframes.jpg, sits beside this file. All this
program does is copy that sheet to the output path make.fun
expects and print the path, so the judge can see it.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    sheet = os.path.join(HERE, "keyframes.jpg")
    if not os.path.isfile(sheet):
        raise SystemExit(f"missing keyframe sheet: {sheet}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(sheet, out)
    print(out)


if __name__ == "__main__":
    main()
