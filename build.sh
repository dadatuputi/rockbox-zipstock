#!/bin/sh
# Builds zipstock-theme.zip: the theme, the install notes and the licence,
# plus two files for older Rockbox builds in FOR-OLDER-ROCKBOX/.
set -e
cd "$(dirname "$0")"
rm -f zipstock-theme.zip
cleanup() { rm -rf theme/ZIPSTOCK-README.txt theme/ZIPSTOCK-LICENSE.txt theme/FOR-OLDER-ROCKBOX; }
cleanup
trap cleanup EXIT
cp INSTALL.txt theme/ZIPSTOCK-README.txt
cp LICENSE theme/ZIPSTOCK-LICENSE.txt

# Copies for older Rockbox builds:
# - tagnavi_user.config without %hide_special, which builds before
#   2026-11-21 UTC don't know (they skip a menu line that uses it);
# - keyremap.kmf with the Clip Zip's number before 2026-10-28 (68, not 76).
mkdir -p theme/FOR-OLDER-ROCKBOX
sed -e '/^# %hide_special/,/^# file without it\.$/d' \
    -e 's/[[:space:]]*%hide_special//' theme/.rockbox/tagnavi_user.config \
  > theme/FOR-OLDER-ROCKBOX/tagnavi_user.config
python3 tools/keyremap.py --rockbox-4.0 theme/FOR-OLDER-ROCKBOX/keyremap.kmf >/dev/null
if grep -q '%hide_special' theme/FOR-OLDER-ROCKBOX/tagnavi_user.config; then
  echo "FOR-OLDER-ROCKBOX/tagnavi_user.config still uses %hide_special" >&2
  exit 1
fi
# The comment range above must not have eaten the menus.
if ! grep -q '^%root_menu' theme/FOR-OLDER-ROCKBOX/tagnavi_user.config; then
  echo "FOR-OLDER-ROCKBOX/tagnavi_user.config lost its menus" >&2
  exit 1
fi

(cd theme && zip -qr -X ../zipstock-theme.zip .rockbox FOR-OLDER-ROCKBOX ZIPSTOCK-README.txt ZIPSTOCK-LICENSE.txt -x '*.DS_Store')
echo zipstock-theme.zip
