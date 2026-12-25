"""Checks on tagnavi_user.config that Rockbox doesn't make.

Rockbox has no checker for its database menu files, and when it loads one it
silently skips a line it can't parse (an unknown keyword or operator), and a
menu that names a missing format or submenu just comes up empty. So this
reads the keyword and operator tables from the Rockbox source being tested
(apps/tagtree.c) and fails on:
- a word outside quotes that is not one of that source's keywords,
  operators or the clause joiners ? | &;
- a format (= "name") or submenu (==> "name", %root_menu "name") that the
  file never defines.
It checks words, not grammar: a missing ? before a condition gets past it.

usage: tagnavi-checks.py <rockbox>/apps/tagtree.c tagnavi_user.config...
"""
import re
import sys


def tables(tagtree_c):
    src = open(tagtree_c, encoding="utf-8").read()
    words = {w.lower() for w in re.findall(r'TAG_MATCH\("([^"]+)"', src)}
    ops = set()
    for a, b in re.findall(r"CLAUSE\('(.)',\s*'(.)'", src):
        ops.add(a if b == " " else a + b)
    return words, ops | {"?", "|", "&"}


def check(path, words, ops):
    errors = []
    defined_fmt, defined_menu, used_fmt, used_menu = set(), set(), [], []
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        bare = re.sub(r'"[^"]*"', " ", line)
        for tok in bare.split():
            if tok.lower() not in words and tok not in ops:
                errors.append(f"{path}:{n}: '{tok}' is not a keyword or operator of this Rockbox")
        quoted = re.findall(r'"([^"]*)"', line)
        if line.startswith("%format") and quoted:
            defined_fmt.add(quoted[0])
        if line.startswith("%menu_start") and quoted:
            defined_menu.add(quoted[0])
        if line.startswith("%root_menu") and quoted:
            used_menu.append((n, quoted[0]))
        for name in re.findall(r'==>\s*"([^"]*)"', line):
            used_menu.append((n, name))
        # A format is named by a bare = after a tag; %sort, %limit and %strip
        # take values with = too.
        for m in re.finditer(r'(\S+)\s+=\s*"([^"]*)"', line):
            if m.group(1).lower() not in ("%sort", "%limit", "%strip"):
                used_fmt.append((n, m.group(2)))
    errors += [f"{path}:{n}: format '{x}' is never defined" for n, x in used_fmt if x not in defined_fmt]
    errors += [f"{path}:{n}: menu '{x}' is never defined" for n, x in used_menu if x not in defined_menu]
    if not used_menu or not any(l.startswith("%root_menu") for l in open(path, encoding="utf-8")):
        errors.append(f"{path}: no %root_menu")
    return errors


if __name__ == "__main__":
    words, ops = tables(sys.argv[1])
    errs = [e for p in sys.argv[2:] for e in check(p, words, ops)]
    for e in errs:
        print(f"::error::{e}")
    sys.exit(1 if errs else 0)
