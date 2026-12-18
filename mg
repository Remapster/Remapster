#!/bin/sh
# mapgen from any folder: ./mg <command> <map> ... (tools/mapgen/README.md). It runs in the repository root, so give
# paths as absolute ones. On Windows: mg.cmd.
DEPS=numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl
cd "$(dirname "$0")" || exit 1
exec uv run -q --with "$DEPS" python -m tools.mapgen "$@"
