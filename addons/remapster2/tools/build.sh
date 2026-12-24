#!/usr/bin/env bash
# Builds the addon's DLL for Windower 4 and Ashita v4.
#
#   tools/build.sh           the DLL, in build/remapster2.dll. With REMAPSTER_VERSION that is its version, as package.sh does it
#   tools/build.sh test      the tests that need no Windows
#   tools/build.sh standin   builds the stand-in game of tests/standin and runs the DLL in it, under Wine
#
# Needs lld-link and XWIN_DIR: Microsoft's 32-bit libraries as xwin unpacks them. The stand-in game also needs clang-cl, Wine,
# Xvfb and ASHITA_SDK: the `plugins/sdk` folder of Ashita v4. It keeps a Wine prefix of its own in STANDIN_WINEPREFIX, by default
# in the target folder.
set -euo pipefail
shopt -s inherit_errexit # a failed build must not go on with the DLL of the last one
cd "$(dirname "${BASH_SOURCE[0]}")/.."
triple=i686-pc-windows-msvc
target="$(realpath -m "${CARGO_TARGET_DIR:-target}")"

# dll <target folder> [cargo arguments]: prints where the DLL is
dll() {
  local folder="$1"
  shift
  : "${XWIN_DIR:?set it to the folder with the crt and sdk that xwin unpacked}"
  # 4099: Microsoft's libraries come without their debug information.
  local flags="-Ctarget-feature=+crt-static -Clink-arg=/ignore:4099"
  for lib in crt/lib/x86 sdk/lib/um/x86 sdk/lib/ucrt/x86; do flags+=" -Lnative=$XWIN_DIR/$lib"; done
  # Panics name the file they come from. No folder of this computer goes into the DLL, nor the time of the build.
  local crates sysroot
  sysroot="$(rustc --print sysroot)"
  flags+=" --remap-path-prefix=$sysroot=rust --remap-path-prefix=$PWD=remapster2 --remap-path-prefix=$folder=build"
  cargo fetch --locked --target "$triple" >&2
  for crates in "${CARGO_HOME:-$HOME/.cargo}"/registry/src/*; do flags+=" --remap-path-prefix=$crates=crates"; done
  flags+=" -Cstrip=symbols -Clink-arg=/DEBUG:NONE -Clink-arg=/Brepro"
  CARGO_TARGET_I686_PC_WINDOWS_MSVC_LINKER=lld-link CARGO_TARGET_I686_PC_WINDOWS_MSVC_RUSTFLAGS="$flags" \
    cargo build --release --target "$triple" --target-dir "$folder" -p rm-game "$@" >&2
  echo "$folder/$triple/release/remapster2.dll"
}

# One release has one version: the Lua file asks the DLL for the same one.
version="$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)"
grep -q "^_addon.version = '$version'" windower/remapster2.lua || {
  echo "windower/remapster2.lua does not have version $version of Cargo.toml" >&2
  exit 1
}

case "${1:-}" in
  "")
    built="$(dll "$target")"
    install -Dm644 "$built" build/remapster2.dll
    echo "build/remapster2.dll $version, $(($(stat -c %s build/remapster2.dll) / 1024)) KB"
    ;;
  test)
    cargo test --workspace
    lua5.1 tests/windower.lua
    ;;
  standin)
    # A folder of its own, so that a DLL with test hooks can never be taken for the real one.
    run="$target/standin"
    built="$(dll "$run" --features standin)"
    tests/standin/run.sh "$built" "$run"
    ;;
  *)
    sed -n '2,/^set/{/^#/p}' "${BASH_SOURCE[0]}" >&2
    exit 2
    ;;
esac
