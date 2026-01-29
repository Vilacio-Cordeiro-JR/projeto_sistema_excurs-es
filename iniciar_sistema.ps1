# Script de Inicializacao Automatica do Sistema Lemetur
# Este script configura, inicia o backend e abre o frontend automaticamente

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Sistema de Gestao Lemetur - Iniciar  " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar se esta no diretorio correto
if (-not (Test-Path "backend\app.py")) {
    Write-Host "ERRO: Execute este script a partir do diretorio raiz do projeto!" -ForegroundColor Red
    Read-Host "Pressione Enter para sair"
    exit 1
}

# 1. Verificar Python
Write-Host "[1/6] Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "  [OK] $pythonVersion encontrado" -ForegroundColor Green
} catch {
    Write-Host "  [ERRO] Python nao encontrado! Instale Python 3.8+ primeiro." -ForegroundColor Red
    Read-Host "Pressione Enter para sair"
    exit 1
}

# 2. Criar/Ativar ambiente virtual
Write-Host ""
Write-Host "[2/6] Configurando ambiente virtual..." -ForegroundColor Yellow
if (-not (Test-Path "venv")) {
    Write-Host "  Criando ambiente virtual..." -ForegroundColor Gray
    python -m venv venv
    Write-Host "  [OK] Ambiente virtual criado" -ForegroundColor Green
} else {
    Write-Host "  [OK] Ambiente virtual ja existe" -ForegroundColor Green
}

# 3. Instalar dependencias
Write-Host ""
Write-Host "[3/6] Instalando dependencias..." -ForegroundColor Yellow
& .\venv\Scripts\python.exe -m pip install -q --upgrade pip
& .\venv\Scripts\pip.exe install -q -r requirements.txt
if ($LASTEXITCODE -eq 0) {
    Write-Host "  [OK] Dependencias instaladas" -ForegroundColor Green
} else {
    Write-Host "  [ERRO] Erro ao instalar dependencias" -ForegroundColor Red
    Read-Host "Pressione Enter para sair"
    exit 1
}

# 4. Inicializar banco de dados (se nao existir)
Write-Host ""
Write-Host "[4/6] Verificando banco de dados..." -ForegroundColor Yellow
if (-not (Test-Path "lemetur.db")) {
    Write-Host "  Criando banco de dados..." -ForegroundColor Gray
    & .\venv\Scripts\python.exe init_db.py
    Write-Host "  [OK] Banco de dados criado" -ForegroundColor Green
} else {
    Write-Host "  [OK] Banco de dados ja existe" -ForegroundColor Green
}

# 5. Iniciar servidor backend em segundo plano
Write-Host ""
Write-Host "[5/6] Iniciando servidor backend..." -ForegroundColor Yellow

# Matar processos Flask antigos se existirem
Get-Process python -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2

# Criar script temporario para iniciar o backend
$tempScript = Join-Path $PSScriptRoot "temp_start_backend.ps1"
$pythonExe = Join-Path $PSScriptRoot "venv\Scripts\python.exe"
$backendPath = Join-Path $PSScriptRoot "backend"

@"
Set-Location '$backendPath'
& '$pythonExe' app.py
"@ | Out-File -FilePath $tempScript -Encoding ASCII

# Iniciar Flask em uma nova janela
$job = Start-Process powershell -ArgumentList "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", $tempScript -PassThru

Write-Host "  [OK] Servidor backend iniciado (PID: $($job.Id))" -ForegroundColor Green
Write-Host "  Aguardando servidor ficar pronto..." -ForegroundColor Gray

# Aguardar o servidor iniciar (testar conexao)
$maxAttempts = 30
$attempt = 0
$serverReady = $false

while ($attempt -lt $maxAttempts -and -not $serverReady) {
    Start-Sleep -Milliseconds 500
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:5000/api/clientes" -Method GET -TimeoutSec 1 -ErrorAction SilentlyContinue
        $serverReady = $true
    } catch {
        $attempt++
    }
}

if ($serverReady) {
    Write-Host "  [OK] Servidor backend respondendo" -ForegroundColor Green
} else {
    Write-Host "  [AVISO] Servidor pode estar demorando para iniciar..." -ForegroundColor Yellow
}

# Remover script temporario
Remove-Item $tempScript -ErrorAction SilentlyContinue

# 6. Abrir frontend no navegador
Write-Host ""
Write-Host "[6/6] Abrindo interface frontend..." -ForegroundColor Yellow
$frontendPath = Join-Path $PSScriptRoot "frontend\index.html"
Start-Process $frontendPath
Write-Host "  [OK] Frontend aberto no navegador" -ForegroundColor Green

# Resumo final
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Sistema iniciado com sucesso!         " -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  Backend API:  http://localhost:5000" -ForegroundColor White
Write-Host "  Frontend:     Aberto no navegador" -ForegroundColor White
Write-Host "  PID Backend:  $($job.Id)" -ForegroundColor White
Write-Host ""
Write-Host "  Para encerrar o sistema:" -ForegroundColor Yellow
Write-Host "  1. Feche a janela do backend, OU" -ForegroundColor Gray
Write-Host "  2. Execute: Get-Process python | Stop-Process -Force" -ForegroundColor Gray
Write-Host ""
Write-Host "Pressione Enter para fechar esta mensagem..." -ForegroundColor Cyan
Write-Host "(O backend continuara rodando em segundo plano)" -ForegroundColor Gray
Read-Host
