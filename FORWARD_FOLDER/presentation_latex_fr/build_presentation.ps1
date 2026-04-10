$ErrorActionPreference = "Stop"

$miktexBin = "C:\Users\nadir\AppData\Local\Programs\MiKTeX\miktex\bin\x64"
$pdflatex = Join-Path $miktexBin "pdflatex.exe"

if (-not (Test-Path $pdflatex)) {
    throw "pdflatex.exe not found at $pdflatex"
}

$env:PATH = "$miktexBin;$env:PATH"
Set-Location $PSScriptRoot

Write-Host "Checking referenced assets..."
python ".\scripts\check_assets.py"

Write-Host "Compiling presentation (pass 1)..."
& $pdflatex -interaction=nonstopmode -halt-on-error main.tex

Write-Host "Compiling presentation (pass 2)..."
& $pdflatex -interaction=nonstopmode -halt-on-error main.tex

Write-Host "Done. Output: $PSScriptRoot\main.pdf"
