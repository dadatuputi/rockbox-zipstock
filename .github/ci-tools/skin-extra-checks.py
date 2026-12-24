"""The skin checks that Rockbox's checkwps (run first in CI) doesn't make.

checkwps parses the skins and loads their fonts and bitmaps as the player
would, but passes these mistakes, which on the player only show as a
missing or garbled picture or an empty area:

- %xd(label,N) with N past the count in %xl(label,file,x,y,count);
- %xl(...,count) on a bitmap whose height isn't a multiple of count;
- %Vd(label) naming a viewport no %Vl or %Vi defines.

They replace those parts of the custom skin checker this repository used to
carry. Run from the folder holding .rockbox:

    python3 skin-extra-checks.py .rockbox/wps/zipstock.sbs ...
"""
import os
import re
import sys

from PIL import Image

bad = False


def fail(path, n, msg):
    global bad
    print(f"::error file={path},line={n}::{msg}")
    bad = True


for path in sys.argv[1:]:
    lines = [ln for ln in open(path, encoding="utf-8").read().splitlines()]
    code = [("" if ln.lstrip().startswith("#") else ln) for ln in lines]
    images = os.path.join(os.path.dirname(path), os.path.splitext(os.path.basename(path))[0])
    counts, viewports = {}, set()
    for n, line in enumerate(code, 1):
        for label, name, count in re.findall(r"%xl\((\w+),([^,()]+),[^,()]+,[^,()]+(?:,(\d+))?\)", line):
            counts[label] = int(count or 1)
            try:
                height = Image.open(os.path.join(images, name)).height
            except OSError as e:
                fail(path, n, f"can't read {name}: {e}")
                continue
            if height % counts[label]:
                fail(path, n, f"{name} is {height} px tall, not a multiple of {counts[label]}")
        viewports.update(re.findall(r"%V[li]\((\w+),", line))
    for n, line in enumerate(code, 1):
        for label, sub in re.findall(r"%xd\((\w+)(?:,(\d+))?[,)]", line):
            if label not in counts:
                fail(path, n, f"%xd({label}) has no %xl")
            elif sub and not 1 <= int(sub) <= counts[label]:
                fail(path, n, f"%xd({label},{sub}), but {label} has {counts[label]}")
        for label in re.findall(r"%Vd\((\w+)\)", line):
            if label not in viewports:
                fail(path, n, f"%Vd({label}) names no viewport")
sys.exit(bad)
