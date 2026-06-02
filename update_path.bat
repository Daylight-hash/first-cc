@echo off
setlocal enabledelayedexpansion

for /f "tokens=2*" %%a in ('reg query "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH ^| findstr /i PATH') do (
    set "current_path=%%b"
)

set "new_paths=d:\Desktop\c_code\nodejs\node-v22.1.0-win-x64;d:\Desktop\c_code\nodejs\npm-global"

echo Current PATH: !current_path!
echo.
echo Adding paths: !new_paths!

reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH /t REG_EXPAND_SZ /d "!new_paths!;!current_path!" /f

if %errorlevel% equ 0 (
    echo.
    echo System PATH updated successfully!
) else (
    echo.
    echo Failed to update system PATH. Error: %errorlevel%
)

pause