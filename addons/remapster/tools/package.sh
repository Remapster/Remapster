#!/usr/bin/env bash
# Builds what players install, from the commit that is checked out: a zip for Windower and one for Ashita, in build/packages of the
# repository or in the folder after --out. Each has the DLL, all finished maps, our theme to look at, the guide, the install text and the
# licences. It publishes nothing. If something is in a zip that must not leave this computer, there is no zip (tools/addon/leaks.py).
#
#   tools/package.sh [--out FOLDER] [--dll FILE]
#
# Needs uv, and what tools/build.sh needs for the DLL. --dll takes one that is already built, of the same commit, with
# REMAPSTER_VERSION="$(tools/build.sh version)" tools/build.sh.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../../.."
exec uv run -q --python "$(cat tools/mapgen/python-version)" --with-requirements tools/addon/requirements.txt \
  python -m tools.addon.package "$@"
