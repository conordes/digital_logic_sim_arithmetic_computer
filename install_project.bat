@echo off
set "TARGET=%USERPROFILE%\AppData\LocalLow\SebastianLague\Digital Logic Sim\Projects"
if not exist "%TARGET%" mkdir "%TARGET%"
xcopy /E /I /Y "%~dp0arithmetic_computer" "%TARGET%\arithmetic_computer"
echo.
echo Done! arithmetic_computer has been installed into Digital Logic Sim.
echo Open Digital Logic Sim, click Open Project, and select arithmetic_computer.
pause