@echo off
title Narayan Public School - Live App Launcher
cd /d "%~dp0"

echo ============================================================
echo   Narayan Public School - Live App + Public Tunnel
echo ============================================================
echo.

REM Kill any old process on port 5000 if needed
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":5000" ^| findstr "LISTENING"') do (
    taskkill /F /PID %%a >nul 2>&1
)

echo [1/2] Starting Waitress Production Server (http://127.0.0.1:5000)...
start "NPS-Server" /min C:\Users\User\AppData\Local\Python\pythoncore-3.14-64\python.exe run.py --prod

timeout /t 3 /nobreak >nul

echo [2/2] Starting Cloudflare Public HTTPS Tunnel...
echo (Neeche jo https://....trycloudflare.com link aayega wahi public link hai)
echo.
C:\Users\User\AppData\Local\cloudflared.exe tunnel --protocol http2 --url http://127.0.0.1:5000
pause
