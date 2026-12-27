@echo off
rem Double click: starts the map editor (mg edit) and says what is missing. docs/map-editor.md explains the rest.
setlocal
title Map editor
cd /d "%~dp0"
rem where winget and uv's own installer put uv: a window opened before the install does not know it yet
set "PATH=%PATH%;%LOCALAPPDATA%\Microsoft\WinGet\Links;%USERPROFILE%\.local\bin;%ProgramFiles%\Git\cmd"
set MISSING=
if not exist ".git" (
  echo This folder is not a clone of the repository. A downloaded ZIP is not enough.
  echo   Do step 3 of docs\map-editor.md.
  set MISSING=1
)
where git >nul 2>nul || (
  echo Git is missing. Open PowerShell and type:
  echo   winget install --id Git.Git -e --source winget
  set MISSING=1
)
where uv >nul 2>nul || (
  echo uv is missing. Open PowerShell and type:
  echo   winget install --id astral-sh.uv -e --source winget
  set MISSING=1
)
if defined MISSING (
  echo.
  echo Then close this window and double click "Map editor" again.
  pause
  exit /b 1
)
echo Looking for the fonts and the drawing program. The first time they are downloaded, which takes some minutes.
call mg.cmd install fonts rsvg
if errorlevel 1 (
  echo.
  echo Something could not be installed. Are you online? The lines above say what it was.
  echo Close this window and double click "Map editor" again.
  pause
  exit /b 1
)
echo.
echo The editor opens in your browser. Keep this window open while you work, and close it when you are done.
echo.
call mg.cmd edit %*
if errorlevel 1 (
  echo.
  echo The editor stopped. The lines above say why.
  pause
  exit /b 1
)
