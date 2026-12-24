#!/bin/sh
# Builds zipstock-theme.zip: the theme, the install notes and the licence,
# plus two files for older Rockbox builds in FOR-OLDER-ROCKBOX/.
#
# The zip is reproducible: the same commit gives the same bytes. Files go in
# sorted, with no directory entries or extra attributes, each dated
# SOURCE_DATE_EPOCH in UTC: by default the last commit's time, or, outside
# a git checkout, the current time (set SOURCE_DATE_EPOCH to reproduce one).
set -e
cd "$(dirname "$0")"
: "${SOURCE_DATE_EPOCH:=$(git log -1 --format=%ct 2>/dev/null || date +%s)}"
STAGE=$(mktemp -d)
trap 'rm -rf "$STAGE"' EXIT
trap 'exit 1' HUP INT TERM
rm -f zipstock-theme.zip

cp -R theme/.rockbox "$STAGE/.rockbox"
find "$STAGE" -name .DS_Store -exec rm -f {} +
cp INSTALL.txt "$STAGE/ZIPSTOCK-README.txt"
cp LICENSE "$STAGE/ZIPSTOCK-LICENSE.txt"
cp LICENSES/GPL-2.0-or-later.txt "$STAGE/ZIPSTOCK-GPL-2.0.txt"

# Copies for older Rockbox builds:
# - tagnavi_user.config without %hide_special, which builds before
#   2026-11-21 UTC don't know (they skip a menu line that uses it);
# - keyremap.kmf with the Clip Zip's number before 2026-10-28 (68, not 76).
OLDER="$STAGE/FOR-OLDER-ROCKBOX"
mkdir "$OLDER"
sed -e '/^# %hide_special/,/file without it\.$/d' \
    -e 's/[[:space:]]*%hide_special//' theme/.rockbox/tagnavi_user.config \
  > "$OLDER/tagnavi_user.config"
python3 tools/keyremap.py --rockbox-4.0 "$OLDER/keyremap.kmf" >/dev/null
if grep -q '%hide_special' "$OLDER/tagnavi_user.config"; then
  echo "FOR-OLDER-ROCKBOX/tagnavi_user.config still uses %hide_special" >&2
  exit 1
fi
# The comment range above must not have eaten the menus.
if ! grep -q '^%root_menu' "$OLDER/tagnavi_user.config"; then
  echo "FOR-OLDER-ROCKBOX/tagnavi_user.config lost its menus" >&2
  exit 1
fi

OUT="$PWD/zipstock-theme.zip"
cd "$STAGE"
# Same date and mode on every file, whatever the clone or umask (python3:
# BSD and GNU date differ on turning an epoch into a date).
find . -type f -exec chmod 644 {} +
python3 -c 'import os, sys
t = int(sys.argv[1])
for d, _, fs in os.walk("."):
    for f in fs:
        os.utime(os.path.join(d, f), (t, t))' "$SOURCE_DATE_EPOCH"
find . -type f | sed 's|^\./||' | LC_ALL=C sort | TZ=UTC zip -q -X -D "$OUT" -@
echo zipstock-theme.zip
