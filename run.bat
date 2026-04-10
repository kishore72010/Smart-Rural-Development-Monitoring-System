@echo off
:: Force enable ANSI escape sequences for regular CMD on Windows 10+
setlocal enabledelayedexpansion
for /F "delims=#" %%E in ('"prompt #$E# & for %%E in (1) do rem"') do set "ESC=%%E"

echo !ESC![36m=========================================================!ESC![0m
echo !ESC![1;32m      SMART RURAL DEVELOPMENT MONITORING SYSTEM          !ESC![0m
echo !ESC![36m=========================================================!ESC![0m
echo.
echo !ESC![33m[1/2]!ESC![0m !ESC![37mInstalling Requirements (this may take a moment)...!ESC![0m
python -m pip install -r requirements.txt -q
echo.
echo !ESC![33m[2/2]!ESC![0m !ESC![37mStarting Uvicorn Web Server...!ESC![0m
echo !ESC![32mServer will be available at: !ESC![4mhttp://127.0.0.1:8000!ESC![0m
echo.
python -m uvicorn app.main:app --reload

pause
