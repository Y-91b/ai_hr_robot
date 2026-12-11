@echo off
rem ============================================================
rem  AI-HR robot - one click local service (DingTalk channel)
rem  Loads .env.dingtalk and allows the one-time channel switch
rem  feishu -> dingtalk. Close the window = stop the service.
rem
rem  NOTE: keep this file ASCII-only (cmd.exe ANSI parsing).
rem ============================================================
chcp 65001 >nul
cd /d "%~dp0..\.."
set PYTHONIOENCODING=utf-8
set AIHR_ENV_FILE=.env.dingtalk
set ALLOW_IM_CHANNEL_SWITCH=true
title AI-HR robot - DingTalk (port 8000)

echo ============================================================
echo   AI-HR recruiting robot  -  local service (DINGTALK)
echo ------------------------------------------------------------
echo   admin     http://127.0.0.1:8000/admin
echo   health    http://127.0.0.1:8000/health
echo ------------------------------------------------------------
echo   Wait for "Application startup complete", then open a link.
echo   Watch for "im.channel.switched" (feishu -^> dingtalk).
echo   Close this window to stop the service.
echo ============================================================
echo.

if not exist ".venv\Scripts\python.exe" (
  echo [ERROR] .venv\Scripts\python.exe not found.
  echo         Keep this file inside tests\bat\ of the project.
  echo.
  pause
  exit /b 1
)

if not exist ".env.dingtalk" (
  echo [ERROR] .env.dingtalk not found in project root.
  echo.
  pause
  exit /b 1
)

".venv\Scripts\python.exe" -m core.main

echo.
echo ============================================================
echo   Service stopped. Exit code: %ERRORLEVEL%
echo   If it exited with an error, screenshot the red text above.
echo ============================================================
pause
