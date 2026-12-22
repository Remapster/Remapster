@echo off
rem Python with every package the map pipeline uses, from any folder: mgpy script.py ...
setlocal
rem one OpenBLAS thread: a thread per CPU costs each start about a CPU second, and thin products lose by it
if not defined OPENBLAS_NUM_THREADS set OPENBLAS_NUM_THREADS=1
rem text is UTF-8, whatever the system's own encoding is
set PYTHONUTF8=1
rem the versions of Python and the packages: tools\mapgen\python-version and requirements.txt
for /f "usebackq" %%v in ("%~dp0tools\mapgen\python-version") do set PY=%%v
uv run -q --python %PY% --with-requirements "%~dp0tools\mapgen\requirements.txt" python %*
exit /b %ERRORLEVEL%
