# Granny Sage - stop other Streamlit apps, then run THIS project only
$ProjectRoot = $PSScriptRoot
Set-Location $ProjectRoot

$Python = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    Write-Host "Virtual env not found. Run: python -m venv .venv; .\.venv\Scripts\pip install -r requirements.txt"
    exit 1
}

function Stop-StreamlitPort($port) {
    $conns = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
    foreach ($c in $conns) {
        Stop-Process -Id $c.OwningProcess -Force -ErrorAction SilentlyContinue
    }
}

Write-Host "Stopping old Streamlit apps on ports 8501, 8502, 8503..."
foreach ($p in 8501, 8502, 8503) { Stop-StreamlitPort $p }
Start-Sleep -Seconds 1

$Port = 8503
$env:EDUBOT_APP = "granny-sage"
$Url = "http://localhost:$Port"
$AppPath = Join-Path $ProjectRoot "app.py"

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  GRANNY SAGE (Class 1 Science)" -ForegroundColor Green
Write-Host "  Open this URL in your browser:" -ForegroundColor Green
Write-Host "  $Url" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Do NOT use localhost:8501 - that may be another project" -ForegroundColor Yellow
Write-Host ""

& $Python -m streamlit run $AppPath --server.port $Port
