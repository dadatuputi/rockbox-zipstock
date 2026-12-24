"""Fail if a skin draws a sub-image its bitmap doesn't have.

Rockbox's checkwps (run first in CI) parses the skins and loads their
bitmaps, but doesn't check the number in %xd(label,N) against the count
given in %xl(label,file,x,y,count); a wrong number only shows on the player
as a missing picture. It replaces that part of the custom skin checker this repository used to carry.

    python3 subimages.py SKIN...
"""
import re
import sys

bad = 0
for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read()
    counts = {m[0]: int(m[1] or 1) for m in
              re.findall(r"%xl\((\w+),[^,()]+,[^,()]+,[^,()]+(?:,(\d+))?\)", text)}
    for n, line in enumerate(text.splitlines(), 1):
        for label, sub in re.findall(r"%xd\((\w+)(?:,(\d+))?[,)]", line):
            if label not in counts:
                print(f"{path}:{n}: %xd({label}) has no %xl")
                bad = 1
            elif sub and not 1 <= int(sub) <= counts[label]:
                print(f"{path}:{n}: %xd({label},{sub}) but {label} has {counts[label]}")
                bad = 1
sys.exit(bad)
