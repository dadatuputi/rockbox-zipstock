"""Write .rockbox/keyremap.kmf: the Clip Zip's back button goes back, as on
the stock firmware.

Rockbox maps a short press of that button (BUTTON_HOME) to "main menu" in
lists and to "Now Playing" on the main menu, so it seems to do nothing. This
remaps only that button, in the list and menu contexts: a short press is
Back (ACTION_STD_CANCEL), holding it is the main menu (ACTION_STD_MENU).
Everything else keeps Rockbox's own keymap.

The file is apps/core_keymap.c's format: an array of struct button_mapping
(three int32: action, button, pre-button), little-endian. Entry 0 is a header
Rockbox checks against its own build (version, LAST_ACTION_PLACEHOLDER and
TARGET_ID), so a firmware whose action numbers differ refuses the file at
boot instead of misreading it. Then a lookup table of contexts, then each
context's mappings, each list ending in a sentinel.

Rockbox's own Key Remap plugin writes the same format, but only on the
player, by hand, a key at a time; this script makes the file reproducible.

The numbers come from Clip Zip simulators built from Rockbox's source of
2026-10-25 and 2026-12-23 (gdb on rockboxui), and from button-target.h and
button.h. The action numbers are the same in both and in Rockbox 4.0 (its
apps/action.h at tag v4.0-final differs only in touchscreen-only actions,
which the Clip Zip doesn't build), but the Clip Zip's TARGET_ID changed from
68 to 76 on 2026-10-28 (Rockbox commit cf4afcc1, "configure: Ensure all
target_ids are *unique*"). So there are two files: the default, for
development builds from 2026-10-28 on, and --rockbox-4.0, for Rockbox 4.0
and development builds before that date.

CI compiles .github/ci-tools/keyremap-constants.c against each Rockbox
source it tests and fails if one of the action, context, button, version or
target numbers differs from that source's. The --rockbox-4.0 file is not
checked, since both sources are newer than 4.0.

    python3 tools/keyremap.py [--rockbox-4.0] [OUT]
"""
import struct

# apps/action.h, as built for the Clip Zip
ACTION_STD_CANCEL = 11
ACTION_STD_MENU = 13
LAST_ACTION_PLACEHOLDER = 179
CONTEXT_STD, CONTEXT_TREE, CONTEXT_MAINMENU, CONTEXT_LIST = 0, 2, 4, 6
CONTEXT_REMAPPED = 0x08000000
CONTEXT_STOPSEARCHING = 0xFFFFFFFF
TARGET_ID = 76                      # sansaclipzip, builds from 2026-10-28
TARGET_ID_4_0 = 68                  # Rockbox 4.0 and earlier builds
KEYREMAP_VERSION = 1

# firmware: button-target.h (sansa-clipzip) and export/button.h
BUTTON_NONE = 0
BUTTON_HOME = 0x00000001
BUTTON_REL = 0x02000000
BUTTON_REPEAT = 0x04000000

BACK = [
    (ACTION_STD_CANCEL, BUTTON_HOME | BUTTON_REL, BUTTON_HOME),
    (ACTION_STD_MENU, BUTTON_HOME | BUTTON_REPEAT, BUTTON_HOME),
]
CONTEXTS = [CONTEXT_STD, CONTEXT_TREE, CONTEXT_MAINMENU, CONTEXT_LIST]
SENTINEL = (CONTEXT_STOPSEARCHING, BUTTON_NONE, BUTTON_NONE)


def build(target_id=TARGET_ID):
    lut, blocks = [], []
    first = len(CONTEXTS) + 1                  # after the table and its end
    for ctx in CONTEXTS:
        lut.append((CONTEXT_REMAPPED | ctx, first + len(blocks), len(BACK)))
        blocks += BACK + [SENTINEL]
    body = lut + [SENTINEL] + blocks
    header = (KEYREMAP_VERSION, LAST_ACTION_PLACEHOLDER | (target_id << 8), len(body) + 1)
    return b"".join(struct.pack("<III", *(v & 0xFFFFFFFF for v in e)) for e in [header] + body)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Write ZipStock's keyremap.kmf.")
    ap.add_argument("out", nargs="?", default="theme/.rockbox/keyremap.kmf")
    ap.add_argument("--rockbox-4.0", dest="old", action="store_true",
                    help="for Rockbox 4.0 and builds before 2026-10-28")
    a = ap.parse_args()
    with open(a.out, "wb") as f:
        f.write(build(TARGET_ID_4_0 if a.old else TARGET_ID))
    print(a.out)
