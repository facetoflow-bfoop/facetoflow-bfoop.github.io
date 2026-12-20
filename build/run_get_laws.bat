@echo off
chcp 65001 >nul
set PYTHONUTF8=1
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 "%~dp0get_laws.py"
) else if exist "C:\docling-env312\Scripts\python.exe" (
  "C:\docling-env312\Scripts\python.exe" "%~dp0get_laws.py"
) else (
  python "%~dp0get_laws.py"
)
if errorlevel 1 pause
