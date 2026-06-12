# Launch Streamlit App for Spark Optimizer
# Windows PowerShell Script

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  Spark Optimizer - Streamlit App" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Check if requirements are installed
Write-Host "Checking dependencies..." -ForegroundColor Yellow

$packages = @("streamlit", "langchain", "langchain-groq", "python-dotenv")
foreach ($package in $packages) {
    $installed = pip show $package 2>$null
    if ($installed) {
        Write-Host "✓ $package is installed" -ForegroundColor Green
    } else {
        Write-Host "✗ $package is NOT installed" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "Installing missing dependencies..." -ForegroundColor Yellow
pip install -q -r requirements_streamlit.txt

Write-Host ""
Write-Host "Starting Streamlit application..." -ForegroundColor Cyan
Write-Host "The app will open at: http://localhost:8501" -ForegroundColor Green
Write-Host ""

# Launch Streamlit
streamlit run streamlit_app.py
