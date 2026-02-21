@echo off
echo ==========================================
echo    EXE CONVERSION TOOL (PyInstaller)
echo ==========================================

:: Step 1: Check for Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    pause
    exit /b
)

:: Step 2: Install PyInstaller if not present
echo [1/3] Checking/Installing PyInstaller...
pip install pyinstaller

:: Step 3: Run PyInstaller
echo [2/3] Converting obfuscator.py to EXE...
pyinstaller --onefile --noconsole obfuscator.py

:: Step 4: Cleanup
echo [3/3] Cleaning up temporary files...
if exist build rd /s /q build
if exist __pycache__ rd /s /q __pycache__
if exist obfuscator.spec del /q obfuscator.spec

echo ==========================================
echo    DONE! Check the 'dist' folder.
echo ==========================================
pause
