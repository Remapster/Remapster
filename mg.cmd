@echo off
rem mapgen from any folder: mg <command> <map> ... (tools/mapgen/README.md). It runs in the repository
rem root, so give paths as absolute ones.
setlocal
rem one OpenBLAS thread: a thread per CPU costs each start about a CPU second, and thin products lose by it
if not defined OPENBLAS_NUM_THREADS set OPENBLAS_NUM_THREADS=1
rem text is UTF-8, whatever the system's own encoding is
set PYTHONUTF8=1
rem the versions of Python and the packages: tools\mapgen\python-version and requirements.txt
for /f "usebackq" %%v in ("%~dp0tools\mapgen\python-version") do set PY=%%v
cd /d "%~dp0"
uv run -q --python %PY% --with-requirements tools\mapgen\requirements.txt python -m tools.mapgen %*
exit /b %ERRORLEVEL%
