# Notes for automated contributors

Read the charter first: https://github.com/dadatuputi/tools/blob/main/charter/CHARTER.md

Names of commits, pull requests and issues, and release version numbers, follow the shared standards: https://github.com/dadatuputi/tools/blob/main/STANDARDS.md

Prefer Rockbox's own tools and established formats; custom code needs a
written reason.

Custom code kept on purpose (departures from C2), and where its reason is
written down:

- `tools/ttf2fnt.py` instead of Rockbox's `convttf`: README, "Why the fonts
  have their own converter".
- `tools/images.py`: draws the bitmaps so CI can check them byte for byte
  (README, Layout).
- `tools/keyremap.py` instead of the on-player Key Remap plugin: the plugin
  can't be scripted or checked (README, Layout; the script's docstring).
- `.github/ci-tools/skin-extra-checks.py` and `tagnavi-checks.py`: checks
  Rockbox's `checkwps` doesn't make, and Rockbox has no checker for
  database menus (their docstrings).

Before changing the theme, read README.md's Development section. CI must
pass; see "CI and releases" there.
