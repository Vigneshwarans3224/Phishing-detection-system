# PhishGuard PowerShell Launcher
# Right-click and "Run with PowerShell" or run from terminal

param(
    [switch]$SkipDependencies,
    [switch]$OpenBrowser = $true
)

# Set console colors and title
$Host.UI.RawUI.WindowTitle = "PhishGuard - Phishing Detection System"
$Host.UI.RawUI.BackgroundColor = "Black"
$Host.UI.RawUI.ForegroundColor = "Green"
Clear-Host

# ASCII Art Banner
Write-Host @"
 ██████╗ ██╗  ██╗██╗███████╗██╗  ██╗ ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗ 
 ██╔══██╗██║  ██║██║██╔════╝██║  ██║██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗
 ██████╔╝███████║██║███████╗███████║██║  ███╗██║   ██║███████║██████╔╝██║  ██║
 ██╔═══╝ ██╔══██║██║╚════██║██╔══██║██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║
 ██║     ██║  ██║██║███████║██║  ██║╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝
 ╚═╝     ╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ 
"@ -ForegroundColor Cyan

Write-Host "`n🛡️  Advanced Phishing Detection System" -ForegroundColor Yellow
Write-Host "=====================================`n" -ForegroundColor Yellow

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://python.org" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check dependencies
if (-not $SkipDependencies) {
    Write-Host "🔍 Checking dependencies..." -ForegroundColor Blue
    
    try {
        python -c "import flask, joblib, sklearn" 2>$null
        Write-Host "✅ All dependencies are installed" -ForegroundColor Green
    } catch {
        Write-Host "📦 Installing required packages..." -ForegroundColor Blue
        pip install -r requirements.txt
        
        if ($LASTEXITCODE -ne 0) {
            Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
            Read-Host "Press Enter to exit"
            exit 1
        }
    }
}

# Check if model exists
if (-not (Test-Path "model\url_model.pkl")) {
    Write-Host "🤖 Training machine learning model..." -ForegroundColor Blue
    python train_model.py
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Failed to train model" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
}

Write-Host "✅ All dependencies ready!" -ForegroundColor Green
Write-Host "`n🚀 Starting PhishGuard..." -ForegroundColor Blue
Write-Host "🌐 The application will open in your browser automatically" -ForegroundColor Cyan
Write-Host "📱 You can also access it at: http://127.0.0.1:5000" -ForegroundColor Cyan
Write-Host "`nPress Ctrl+C to stop the server`n" -ForegroundColor Yellow

# Start the application
try {
    python run_app.py
} catch {
    Write-Host "`n🛑 Server stopped" -ForegroundColor Red
    Write-Host "👋 Thanks for using PhishGuard!" -ForegroundColor Yellow
}

Read-Host "Press Enter to exit"
