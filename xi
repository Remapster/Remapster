#!/bin/sh
# ximap from any folder, on the repository's zones/ and work root: ./xi crop <zone> <map> ... (SPEC 26). On Windows:
# xi.cmd. A sandbox has its own xi, for its own folder.
exec "$(dirname "$0")/mgpy" "$(cd "$(dirname "$0")" && pwd)/tools/mapgen/agent/ximap.py" "$@"
