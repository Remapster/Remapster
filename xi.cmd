@echo off
rem ximap from any folder, on the repository's zones/ and work root (SPEC 26). A sandbox has its own xi.
setlocal
call "%~dp0mgpy.cmd" "%~dp0tools\mapgen\agent\ximap.py" %*
exit /b %ERRORLEVEL%
