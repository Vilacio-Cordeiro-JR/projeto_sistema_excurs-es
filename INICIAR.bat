@echo off
chcp 65001 >nul
echo ========================================
echo   Sistema Lemetur - Inicializando
echo ========================================
echo.

cd /d "%~dp0"

echo [1/4] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    pause
    exit /b 1
)
echo [OK] Python encontrado

echo.
echo [2/4] Criando ambiente virtual...
if not exist venv (
    python -m venv venv
    echo [OK] Ambiente virtual criado
) else (
    echo [OK] Ambiente virtual ja existe
)

echo.
echo [3/4] Instalando dependencias...
venv\Scripts\pip.exe install -q -r requirements.txt
echo [OK] Dependencias instaladas

echo.
echo [4/4] Iniciando sistema...
if not exist lemetur.db (
    echo Criando banco de dados...
    venv\Scripts\python.exe init_db.py
)

echo.
echo ========================================
echo   Iniciando Backend e Frontend
echo ========================================
echo.
echo Backend API: http://localhost:5000
echo.

REM Matar processos Python anteriores
taskkill /F /IM python.exe >nul 2>&1

REM Aguardar um pouco
timeout /t 1 /nobreak >nul

REM Iniciar backend em nova janela do PowerShell (mais estavel)
start "Lemetur Backend" powershell -NoExit -Command "cd '%~dp0'; .\venv\Scripts\python.exe backend\app.py"

REM Aguardar 5 segundos para o servidor iniciar completamente
echo Aguardando servidor iniciar...
timeout /t 5 /nobreak >nul

REM Abrir frontend no navegador
start "" "%~dp0frontend\index.html"

echo.
echo ========================================
echo   Sistema Iniciado!
echo ========================================
echo Frontend aberto no navegador!
echo.
echo Para encerrar, feche a janela "Lemetur Backend"
echo.
pause
