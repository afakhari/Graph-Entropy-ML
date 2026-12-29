@echo off
setlocal
cd /d "%~dp0"
set "PROFILE=%~1"
if "%PROFILE%"=="" set "PROFILE=core"
if not "%PROFILE%"=="core" if not "%PROFILE%"=="all" (
  echo Usage: run_overnight.bat [core^|all]
  exit /b 2
)
if not exist ".venv\Scripts\python.exe" (
  echo Existing .venv not found. Run install.bat or use your existing Python environment.
  exit /b 1
)
".venv\Scripts\python.exe" -m unittest test_revision test_entropy_scores graph_properties.test_foundation
if errorlevel 1 exit /b 1
".venv\Scripts\python.exe" run_revision.py --smoke
if errorlevel 1 exit /b 1
".venv\Scripts\python.exe" run_revision.py --profile %PROFILE%
if errorlevel 1 exit /b 1
echo Completed %PROFILE% profile. Inspect results_matched_revision\summary.csv
exit /b 0
