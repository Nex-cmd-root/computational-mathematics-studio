@echo off
setlocal enabledelayedexpansion
title Computational Mathematics Studio - Launcher

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not added to PATH.
    echo Please install Python 3.9+ from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Checking required Python libraries...

call :check_install streamlit streamlit
call :check_install numpy numpy
call :check_install plotly plotly
call :check_install matplotlib matplotlib
call :check_install PIL pillow

echo.
echo All required libraries are ready. Launching application...
python -m streamlit run "%~dp0app.py"
pause
exit /b 0

:check_install
python -c "import %~1" >nul 2>&1
if errorlevel 1 (
    echo [INSTALLING] %~2 not found. Installing via pip...
    python -m pip install %~2
    if errorlevel 1 (
        echo [ERROR] Failed to install %~2.
        pause
        exit /b 1
    )
) else (
    echo [OK] %~2 is already installed.
)
exit /b 0
