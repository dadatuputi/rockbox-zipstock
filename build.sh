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

# Rockbox 4.0, and development builds before 2026-11-20, don't know
# %hide_special (they skip a menu line that uses it) and number the Clip Zip
# differently in keyremap.kmf. These copies work there.
mkdir -p theme/FOR-OLDER-ROCKBOX
sed 's/ %hide_special$//' theme/.rockbox/tagnavi_user.config \
  > theme/FOR-OLDER-ROCKBOX/tagnavi_user.config
python3 tools/keyremap.py --rockbox-4.0 theme/FOR-OLDER-ROCKBOX/keyremap.kmf >/dev/null
if grep -q ' %hide_special$' theme/FOR-OLDER-ROCKBOX/tagnavi_user.config; then
  echo "FOR-OLDER-ROCKBOX/tagnavi_user.config still uses %hide_special" >&2
  exit 1
fi

(cd theme && zip -qr -X ../zipstock-theme.zip .rockbox FOR-OLDER-ROCKBOX ZIPSTOCK-README.txt ZIPSTOCK-LICENSE.txt -x '*.DS_Store')
echo zipstock-theme.zip
