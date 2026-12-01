@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

echo ========================================================
echo   Foundry Velox EDS Post-Processing Studio
echo ========================================================

where py >nul 2>nul
if %errorlevel%==0 (
    set "PY=py -3"
) else (
    where python >nul 2>nul
    if %errorlevel% neq 0 (
        echo [오류] Python 3.10 이상이 설치되어 있지 않거나 PATH에 없습니다.
        pause
        exit /b 1
    )
    set "PY=python"
)

%PY% -c "import numpy, scipy, matplotlib" >nul 2>nul
if %errorlevel% neq 0 (
    echo 필수 패키지 설치 중...
    %PY% -m pip install -r requirements.txt
    if %errorlevel% neq 0 goto :failed
)

%PY% -m velox_post.app.studio_launcher
if %errorlevel% neq 0 goto :failed
exit /b 0

:failed
echo.
echo [실행 실패] 위 오류 메시지를 확인하세요.
pause
exit /b 1
