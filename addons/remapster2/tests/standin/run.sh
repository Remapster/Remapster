#!/usr/bin/env bash
# run.sh <DLL built with the feature standin> <work folder>: builds the stand-in game and runs the DLL in it, once for each
# launcher, and once more with a game that has its characters elsewhere. Called by tools/build.sh, which says what it needs.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
dll="$1" work="$2"
: "${XWIN_DIR:?set it to the folder with the crt and sdk that xwin unpacked}"
: "${ASHITA_SDK:?set it to the plugins/sdk folder of Ashita v4}"

# Laid out as in the launchers' folders.
rm -rf "$work/run"
mkdir -p "$work/run/windower/data" "$work/run/ashita/plugins" "$work/run/ashita/resources/remapster2/data" "$work/obj"
cp "$dll" "$work/run/windower/"
cp "$dll" "$work/run/ashita/plugins/"

flags=(--target=i686-pc-windows-msvc /nologo /std:c++20 /O2 /MT /EHsc -w -fuse-ld=lld)
for include in "$XWIN_DIR"/crt/include "$XWIN_DIR"/sdk/include/{ucrt,um,shared} "$ASHITA_SDK/d3d8/includes" "$ASHITA_SDK"; do
  flags+=("/imsvc$include")
done
link=(/link "/libpath:$XWIN_DIR/crt/lib/x86" "/libpath:$XWIN_DIR/sdk/lib/um/x86" "/libpath:$XWIN_DIR/sdk/lib/ucrt/x86")
cd "$here" # clang-cl takes a path that begins with / for an option
clang-cl "${flags[@]}" /LD /DLUA fake.cpp "/Fo$work/obj/lua.obj" "/Fe$work/run/LuaCore.dll" "${link[@]}"
clang-cl "${flags[@]}" /LD fake.cpp "/Fo$work/obj/game.obj" "/Fe$work/run/FFXiMain.dll" "${link[@]}"
ln -sf "$XWIN_DIR/sdk/lib/um/x86/psapi.lib" "$work/obj/Psapi.lib" # Ashita's Memory.h asks for it in this spelling
clang-cl "${flags[@]}" standin.cpp "/Fo$work/obj/standin.obj" "/Fe$work/run/standin.exe" "${link[@]}" "/libpath:$work/obj" "$ASHITA_SDK/d3d8/lib/d3d8.lib" user32.lib dinput8.lib dxguid.lib

export WINEPREFIX="${STANDIN_WINEPREFIX:-$work/wineprefix}" WINEDEBUG=-all LIBGL_ALWAYS_SOFTWARE=1
export WINEDLLOVERRIDES="mscoree,mshtml=;winemenubuilder.exe=d;winedbg.exe=d"
cd "$work/run"
failed=0
for run in windower ashita "windower unknown" "ashita unknown"; do
  read -ra arguments <<<"$run"
  echo "== $run"
  timeout 120 xvfb-run -a -s '-screen 0 1280x1024x24' wine standin.exe "${arguments[@]}" 2>"$work/${run/ /-}.err" || {
    echo "== $run: exit $?, see $work/${run/ /-}.err"
    failed=1
  }
done
# Where the players' settings are, and that the tile thread's last step has run.
for settings in windower/settings ashita/config/remapster2; do
  [ -e "$settings/finished" ] || { echo "FAIL  the last step left nothing in $settings"; failed=1; }
done
exit $failed
