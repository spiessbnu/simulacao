@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "AMB=%LOCALAPPDATA%\simulacao-web"
set "PY=%AMB%\Scripts\python.exe"
if exist "%PY%" goto instalar
echo Preparando o primeiro uso. Isso leva um ou dois minutos.
where py >nul 2>nul && (py -3 -m venv "%AMB%") || (python -m venv "%AMB%")
if not exist "%PY%" (
  echo Python nao encontrado. Instale em https://www.python.org/downloads/
  pause
  exit /b 1
)
:instalar
fc /b requirements-web.txt "%AMB%\instalado.txt" >nul 2>nul && goto abrir
"%PY%" -m pip install --quiet --disable-pip-version-check -r requirements-web.txt
if errorlevel 1 (
  echo Falha ao instalar as bibliotecas. Verifique a internet e tente de novo.
  pause
  exit /b 1
)
copy /y requirements-web.txt "%AMB%\instalado.txt" >nul
:abrir
"%PY%" -m servidor
pause
