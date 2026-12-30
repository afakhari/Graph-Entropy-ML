@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Python environment not found.
  exit /b 1
)
".venv\Scripts\python.exe" run_timing_revision.py %*
if errorlevel 1 exit /b 1
echo Timing revision complete.
