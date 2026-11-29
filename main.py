"""Copy the bundled front-page image to the grader's output directory.

The entry is a program that writes one image to /output/entry.png. The
image itself lives in this repository as entry.png; this program only
copies it, so the run is deterministic and needs no network.
"""
import os
import shutil
import struct


def png_size(path):
    """Pixel size of a PNG from its IHDR chunk; raises if not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("%s is not a PNG" % path)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    width, height = png_size(dst)
    print("wrote %s (%d bytes, %dx%d)" % (dst, os.path.getsize(dst), width, height))


if __name__ == "__main__":
    main()
