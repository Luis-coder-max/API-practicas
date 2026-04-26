@echo off
cd /d "%~dp0"
echo =====================================
echo Instalando dependencias...
echo =====================================
py -m pip install fastapi uvicorn
IF ERRORLEVEL 1 (
  echo.
  echo ERROR: No se pudo usar Python con el comando py.
  echo Prueba instalando Python desde https://www.python.org/downloads/
  pause
  exit /b 1
)
echo.
echo =====================================
echo Iniciando la API...
echo Cuando aparezca 127.0.0.1:8000, abre:
echo http://127.0.0.1:8000/docs
echo =====================================
py -m uvicorn main:app --reload
pause
