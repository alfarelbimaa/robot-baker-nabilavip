"""Entry program: writes the robot-baker picture to /output/entry.png.

The picture is a 1024x1024 PNG held in this repository as entry.png;
the program copies its bytes verbatim, so every run writes the same
image. Standard library only, no network.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
