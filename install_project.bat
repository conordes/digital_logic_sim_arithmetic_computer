@echo off
setlocal

set "SRC=%~dp0arithmetic_computer"
set "BASE=%USERPROFILE%\AppData\LocalLow\SebastianLague"

if not exist "%SRC%" (
    echo [ERROR] Could not find the "arithmetic_computer" folder next to this script.
    pause
    exit /b 1
)

if exist "%BASE%\Digital-Logic-Sim" (
    set "DEST=%BASE%\Digital-Logic-Sim\Projects\arithmetic_computer"
) else if exist "%BASE%\Digital Logic Sim" (
    set "DEST=%BASE%\Digital Logic Sim\Projects\arithmetic_computer"
) else (
    set "DEST=%BASE%\Digital-Logic-Sim\Projects\arithmetic_computer"
)

xcopy "%SRC%" "%DEST%" /E /I /Y >nul
echo [SUCCESS] Installed arithmetic_computer to:
echo %DEST%
echo.
echo Open Digital Logic Sim and click "Open Project" to load it.
pause