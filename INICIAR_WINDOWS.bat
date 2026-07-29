@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>&1
if errorlevel 1 (
    echo Python nao foi encontrado. Instale o Python 3.11 ou superior e marque "Add Python to PATH".
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo Preparando o ambiente na primeira execucao...
    python -m venv .venv
    if errorlevel 1 goto :erro
)

call ".venv\Scripts\activate.bat"
python -m pip install -r requirements.txt
if errorlevel 1 goto :erro

echo.
echo Plataforma pronta em http://127.0.0.1:5000
start "" "http://127.0.0.1:5000"
python app.py
goto :fim

:erro
echo.
echo Nao foi possivel preparar a plataforma. Confira sua conexao e a instalacao do Python.
pause
exit /b 1

:fim
endlocal
