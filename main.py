#!/usr/bin/env python3
"""Half balloon, half meltdown, all proud.

A tiny flour-dusted kitchen robot struts proudly with a hilariously
lopsided sourdough loaf: one end ballooned huge with scoring slashes,
the other drooping over the tray like melting dough. The 1024x1024
picture ships beside this file as base64 text (picture.b64) and is
written deterministically to /output/entry.png, stdlib only.
"""
import base64
import os


def picture_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "picture.b64"), "r", encoding="ascii") as f:
        return base64.b64decode(f.read().strip())


def main():
    picture = picture_bytes()
    if not picture.startswith(b"\xff\xd8\xff"):
        raise ValueError("picture.b64 does not hold a JPEG picture")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(picture)


if __name__ == "__main__":
    main()
