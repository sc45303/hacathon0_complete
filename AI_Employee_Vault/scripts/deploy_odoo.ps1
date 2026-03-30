# Odoo Deployment Script for AI Employee Gold Tier
# Uses Docker Compose to deploy Odoo + PostgreSQL together

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ODOO DEPLOYMENT - Gold Tier AI Employee" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Get script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Check if Docker is running
Write-Host "Checking Docker status..." -ForegroundColor Yellow
try {
    $dockerStatus = docker ps 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Docker is not running!" -ForegroundColor Red
        Write-Host ""
        Write-Host "Please start Docker Desktop and run this script again." -ForegroundColor Yellow
        exit 1
    }
    Write-Host "✅ Docker is running" -ForegroundColor Green
} catch {
    Write-Host "❌ Error checking Docker: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Check if Docker Compose is available
Write-Host "Checking Docker Compose..." -ForegroundColor Yellow
$composeVersion = docker compose version 2>&1
if ($LASTEXITCODE -ne 0) {
    # Try old docker-compose command
    $composeVersion = docker-compose version 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Docker Compose is not installed!" -ForegroundColor Red
        Write-Host ""
        Write-Host "Docker Compose is required. Please install Docker Desktop which includes Compose." -ForegroundColor Yellow
        exit 1
    }
    $composeCommand = "docker-compose"
} else {
    $composeCommand = "docker compose"
}
Write-Host "✅ Docker Compose found: $composeVersion" -ForegroundColor Green

Write-Host ""

# Check if Odoo container already exists
Write-Host "Checking for existing Odoo containers..." -ForegroundColor Yellow
$existingOdoo = docker ps -a --filter "name=odoo" --format "{{.Names}}"
$existingDb = docker ps -a --filter "name=odoo-db" --format "{{.Names}}"

if ($existingOdoo -or $existingDb) {
    Write-Host "⚠️  Odoo containers already exist" -ForegroundColor Yellow
    $remove = Read-Host "Remove existing containers and create new ones? (y/n)"
    if ($remove -eq "y") {
        Write-Host "Stopping existing containers..." -ForegroundColor Yellow
        & $composeCommand -f "$scriptDir\docker-compose.yml" down 2>$null
        Write-Host "✅ Containers removed" -ForegroundColor Green
    } else {
        Write-Host "Starting existing containers..." -ForegroundColor Yellow
        & $composeCommand -f "$scriptDir\docker-compose.yml" up -d
        Write-Host "✅ Odoo should be starting" -ForegroundColor Green
        Write-Host ""
        Write-Host "Access Odoo at: http://localhost:8069" -ForegroundColor Cyan
        exit 0
    }
}

Write-Host ""

# Deploy with Docker Compose
Write-Host "Deploying Odoo + PostgreSQL with Docker Compose..." -ForegroundColor Yellow
Write-Host "This may take a few minutes while downloading images..." -ForegroundColor Yellow
Write-Host ""

& $composeCommand -f "$scriptDir\docker-compose.yml" up -d

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Failed to deploy Odoo" -ForegroundColor Red
    Write-Host ""
    Write-Host "Check logs with: docker compose -f '$scriptDir\docker-compose.yml' logs" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "✅ Containers started!" -ForegroundColor Green

Write-Host ""
Write-Host "Waiting for Odoo to initialize (this takes 2-3 minutes)..." -ForegroundColor Yellow
Write-Host ""

# Wait and show progress
$seconds = 0
$maxSeconds = 180  # 3 minutes
$checkInterval = 10  # Check every 10 seconds

while ($seconds -lt $maxSeconds) {
    Start-Sleep -Seconds $checkInterval
    $seconds += $checkInterval
    Write-Host "  Elapsed: ${seconds}s / ${maxSeconds}s" -ForegroundColor Gray
    
    # Check if Odoo is responding
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8069" -TimeoutSec 5 -UseBasicParsing 2>$null
        if ($response.StatusCode -eq 200) {
            Write-Host ""
            Write-Host "✅ Odoo is responding!" -ForegroundColor Green
            break
        }
    } catch {
        # Still starting up
    }
}

Write-Host ""

# Check container status
Write-Host "Checking container status..." -ForegroundColor Yellow
$containers = & $composeCommand -f "$scriptDir\docker-compose.yml" ps
Write-Host $containers

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ODOO DEPLOYMENT COMPLETE!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📋 NEXT STEPS:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Open browser: http://localhost:8069" -ForegroundColor White
Write-Host ""
Write-Host "2. Create database (first time only):" -ForegroundColor White
Write-Host "   You should see the Odoo database creation page" -ForegroundColor Gray
Write-Host "   - Database name: odoo_db" -ForegroundColor Gray
Write-Host "   - Email: admin@example.com" -ForegroundColor Gray
Write-Host "   - Password: admin" -ForegroundColor Gray
Write-Host ""
Write-Host "3. After login, install 'Invoicing' module:" -ForegroundColor White
Write-Host "   - Click 'Apps' in top menu" -ForegroundColor Gray
Write-Host "   - Search for 'Invoicing'" -ForegroundColor Gray
Write-Host "   - Click 'Install'" -ForegroundColor Gray
Write-Host ""
Write-Host "📝 Credentials file:" -ForegroundColor Cyan
Write-Host "   credentials\odoo_config.json" -ForegroundColor Gray
Write-Host ""
Write-Host "🧪 TEST CONNECTION:" -ForegroundColor Cyan
Write-Host "   python odoo_integration.py --test-connection" -ForegroundColor Gray
Write-Host ""
Write-Host "📊 VIEW LOGS:" -ForegroundColor Cyan
Write-Host "   docker compose -f '$scriptDir\docker-compose.yml' logs -f" -ForegroundColor Gray
Write-Host ""
Write-Host "🛑 STOP ODOO:" -ForegroundColor Cyan
Write-Host "   docker compose -f '$scriptDir\docker-compose.yml' down" -ForegroundColor Gray
Write-Host ""
Write-Host "🔄 RESTART ODOO:" -ForegroundColor Cyan
Write-Host "   docker compose -f '$scriptDir\docker-compose.yml' restart" -ForegroundColor Gray
Write-Host ""
