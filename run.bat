@echo off
cd /d "%~dp0" || exit /b 1
python src\analysis.py || exit /b 1
