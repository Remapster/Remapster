@echo off
rem mapgen from any folder: mg <command> <map> ... (tools/mapgen/README.md). It runs in the repository
rem root, so give paths as absolute ones.
setlocal
rem one OpenBLAS thread: a thread per CPU costs each start about a CPU second, and thin products lose by it
if not defined OPENBLAS_NUM_THREADS set OPENBLAS_NUM_THREADS=1
set DEPS=numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl
cd /d "%~dp0"
uv run -q --with %DEPS% python -m tools.mapgen %*
exit /b %ERRORLEVEL%
