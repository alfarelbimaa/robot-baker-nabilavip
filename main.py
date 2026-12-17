"""Entry program: writes the robot-baker picture to /output/entry.png.

The picture is a 1024x1024 PNG held in this repository as entry.png;
the program copies its bytes verbatim, so every run writes the same
image. Standard library only, no network.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)


def png_dimensions(path: str) -> tuple[int, int]:
    """Read width/height from the PNG IHDR chunk; raise ValueError if not PNG."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1
    try:
        dimensions = png_dimensions(source)
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1
    if dimensions != EXPECTED_SIZE:
        print(f"entry image is {dimensions}, expected {EXPECTED_SIZE}", file=sys.stderr)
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
