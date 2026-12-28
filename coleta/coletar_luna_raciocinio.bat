@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "AMB=%LOCALAPPDATA%\simulacao-coleta"
set "PY=%AMB%\Scripts\python.exe"
if exist "%PY%" goto instalar
where py >nul 2>nul && (py -3 -m venv "%AMB%") || (python -m venv "%AMB%")
if not exist "%PY%" (
  echo Python nao encontrado. Instale em https://www.python.org/downloads/
  pause
  exit /b 1
)
:instalar
"%PY%" -m pip install --quiet --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
  echo Falha ao instalar a biblioteca da OpenAI.
  pause
  exit /b 1
)
"%PY%" coletar_luna_raciocinio.py
pause
