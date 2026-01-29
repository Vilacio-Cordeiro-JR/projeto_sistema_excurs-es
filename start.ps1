# Script de Inicialização do Sistema Lemetur
# Este script configura e inicia o sistema completo

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Sistema de Gestão Lemetur - Iniciar  " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar se está no diretório correto
if (-not (Test-Path "backend\app.py")) {
    Write-Host "ERRO: Execute este script a partir do diretório raiz do projeto!" -ForegroundColor Red
    exit 1
}

# 1. Verificar Python
Write-Host "[1/5] Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "  ✓ $pythonVersion encontrado" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Python não encontrado! Instale Python 3.8+ primeiro." -ForegroundColor Red
    exit 1
}

# 2. Criar/Ativar ambiente virtual
Write-Host ""
Write-Host "[2/5] Configurando ambiente virtual..." -ForegroundColor Yellow
if (-not (Test-Path "venv")) {
    Write-Host "  Criando ambiente virtual..." -ForegroundColor Gray
    python -m venv venv
    Write-Host "  ✓ Ambiente virtual criado" -ForegroundColor Green
} else {
    Write-Host "  ✓ Ambiente virtual já existe" -ForegroundColor Green
}

Write-Host "  Ativando ambiente virtual..." -ForegroundColor Gray
& .\venv\Scripts\Activate.ps1

# 3. Instalar dependências
Write-Host ""
Write-Host "[3/5] Instalando dependências..." -ForegroundColor Yellow
pip install -q -r requirements.txt
if ($LASTEXITCODE -eq 0) {
    Write-Host "  ✓ Dependências instaladas" -ForegroundColor Green
} else {
    Write-Host "  ✗ Erro ao instalar dependências" -ForegroundColor Red
    exit 1
}

# 4. Inicializar banco de dados (se não existir)
Write-Host ""
Write-Host "[4/5] Verificando banco de dados..." -ForegroundColor Yellow
if (-not (Test-Path "lemetur.db")) {
    Write-Host "  Criando banco de dados..." -ForegroundColor Gray
    python init_db.py
    Write-Host "  ✓ Banco de dados criado" -ForegroundColor Green
} else {
    Write-Host "  ✓ Banco de dados já existe" -ForegroundColor Green
}

# 5. Iniciar servidor backend
Write-Host ""
Write-Host "[5/5] Iniciando servidor backend..." -ForegroundColor Yellow
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Sistema iniciado com sucesso!         " -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  Backend API: http://localhost:5000" -ForegroundColor White
Write-Host "  Frontend:    Abra frontend/index.html no navegador" -ForegroundColor White
Write-Host ""
Write-Host "  Pressione Ctrl+C para encerrar" -ForegroundColor Yellow
Write-Host ""

# Iniciar o servidor Flask
Set-Location backend
python app.py
