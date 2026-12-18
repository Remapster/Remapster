@echo off
rem Python with every package the map pipeline uses, from any folder: mgpy script.py ...
setlocal
set DEPS=numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl
uv run -q --with %DEPS% python %*
exit /b %ERRORLEVEL%
