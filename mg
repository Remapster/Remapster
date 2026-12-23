#!/bin/sh
# mapgen from any folder: ./mg <command> <map> ... (tools/mapgen/README.md). It runs in the repository root, so give
# paths as absolute ones. On Windows: mg.cmd.
# one OpenBLAS thread: a thread per CPU costs each start about a CPU second, and thin products (N x 3 by 3 x 3)
# lose by them
OPENBLAS_NUM_THREADS=${OPENBLAS_NUM_THREADS:-1}; export OPENBLAS_NUM_THREADS
# text is UTF-8, whatever the system's own encoding is (Windows)
PYTHONUTF8=1; export PYTHONUTF8
cd "$(dirname "$0")" || exit 1
# the versions of Python and the packages: tools/mapgen/python-version and requirements.txt
read -r PY < tools/mapgen/python-version
[ "$OS" != Windows_NT ] || . ./tools/mapgen/gitbash.sh
exec uv run -q --python "$PY" --with-requirements tools/mapgen/requirements.txt python -m tools.mapgen "$@"
