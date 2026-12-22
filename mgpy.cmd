@echo off
rem Python with every package the map pipeline uses, from any folder: mgpy script.py ...
setlocal
rem one OpenBLAS thread: a thread per CPU costs each start about a CPU second, and thin products lose by it
if not defined OPENBLAS_NUM_THREADS set OPENBLAS_NUM_THREADS=1
set DEPS=numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl
uv run -q --with %DEPS% python %*
exit /b %ERRORLEVEL%
