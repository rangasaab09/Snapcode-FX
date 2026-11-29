@echo off
title SnapCode FX - Mobile Launcher
color 0b
echo ====================================================
echo        Starting SnapCode FX Mobile App...
echo ====================================================
cd /d "%~dp0"
python main.py
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [Notice] Opening via Web Browser Mode...
    python main.py --web
)
pause
