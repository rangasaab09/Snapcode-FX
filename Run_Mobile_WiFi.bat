@echo off
title SnapCode FX - Mobile Phone LAN Server
color 0a
echo ====================================================
echo    SnapCode FX - Testing on Android Mobile via Wi-Fi
echo ====================================================
echo.
echo On your Android phone (connected to same Wi-Fi), open:
echo    http://192.168.29.105:8550
echo.
echo ====================================================
cd /d "%~dp0"
python run_mobile_web.py
pause
