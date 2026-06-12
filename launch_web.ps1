# PowerShell Script - Spark Optimizer Web Launch
# Lancement facile avec navigateur automatique

$ErrorActionPreference = "Continue"

# Configuration
$APP_PORT = 8501
$APP_URL = "http://localhost:$APP_PORT"

# Afficher le header
Clear-Host
Write-Host "╔════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║   ⚡ SPARK OPTIMIZER - WEB LAUNCHER ⚡   ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# 1. Vérifier les dépendances
Write-Host "📦 Vérification des dépendances..." -ForegroundColor Yellow
$packages = @("streamlit", "langchain", "langchain-groq", "python-dotenv")
$missingPackages = @()

foreach ($package in $packages) {
    $installed = pip show $package 2>$null
    if ($installed) {
        Write-Host "  ✓ $package" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $package (manquant)" -ForegroundColor Red
        $missingPackages += $package
    }
}

# 2. Installer les packages manquants
if ($missingPackages.Count -gt 0) {
    Write-Host ""
    Write-Host "Installing missing packages..." -ForegroundColor Yellow
    pip install -q -r requirements_streamlit.txt
    Write-Host "  ✓ Dependencies installed" -ForegroundColor Green
}

# 3. Vérifier les fichiers nécessaires
Write-Host ""
Write-Host "📁 Vérification des fichiers..." -ForegroundColor Yellow
$requiredFiles = @("streamlit_app.py", "llm.py", "spark_rules.json")
foreach ($file in $requiredFiles) {
    if (Test-Path $file) {
        Write-Host "  ✓ $file" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $file (MANQUANT!)" -ForegroundColor Red
    }
}

# 4. Afficher les infos de lancement
Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "🚀 LANCEMENT DE L'APPLICATION" -ForegroundColor Green
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host ""
Write-Host "  🌐 URL Locale:    $APP_URL" -ForegroundColor Green
Write-Host "  📱 Réseau Local:  http://192.168.x.x:$APP_PORT" -ForegroundColor Cyan
Write-Host "  ⏱️  Attente:      3 secondes avant ouverture du navigateur" -ForegroundColor Yellow
Write-Host ""

# 5. Lancer Streamlit et ouvrir le navigateur
Write-Host "Ouverture du navigateur..." -ForegroundColor Yellow
Start-Sleep -Seconds 2

# Ouvrir le navigateur
Start-Process $APP_URL

Write-Host "✓ Navigateur ouvert!" -ForegroundColor Green
Write-Host ""
Write-Host "Lancement de l'application Streamlit..." -ForegroundColor Yellow
Write-Host ""

# 6. Lancer Streamlit
streamlit run streamlit_app.py --server.port $APP_PORT

# 7. Message de fermeture
Write-Host ""
Write-Host "❌ Application fermée" -ForegroundColor Red
Write-Host ""
Read-Host "Appuyez sur Entrée pour fermer cette fenêtre"
