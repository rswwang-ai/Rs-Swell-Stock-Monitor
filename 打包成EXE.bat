@echo off
cd /d "%~dp0"
title 潮汐 打包成 EXE
echo ============================================
echo   潮汐 Tide：打包成 EXE
echo ============================================
echo.
set "SRC="
for /f "delims=" %%f in ('dir /b /o:d "潮汐_v*.py" 2^>nul') do set "SRC=%%f"
if not defined SRC (
  echo 找不到 潮汐_v*.py，請把這個 bat 放在程式同一個資料夾。
  pause
  exit /b 1
)
set "PY=python"
where python >nul 2>nul || set "PY=py"
echo 要打包的程式：%SRC%（資料夾裡最新的一版）
echo.
echo [1/2] 安裝或更新打包工具 PyInstaller 與 pywebview ...
%PY% -m pip install --upgrade pyinstaller pywebview
if errorlevel 1 (
  echo.
  echo 安裝失敗。請確認電腦已安裝 Python，且在命令提示字元輸入 python 能執行。
  pause
  exit /b 1
)
echo.
echo [2/2] 開始打包，大約需要 1 到 3 分鐘 ...
%PY% "%SRC%" --build-exe
echo.
pause
