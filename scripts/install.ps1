$ErrorActionPreference = 'Stop'

Write-Host "== CatAnime Terminal: Instalación global con pipx ==" -ForegroundColor Cyan

# 1) Instalar pipx si no existe
if (-not (Get-Command pipx -ErrorAction SilentlyContinue)) {
  Write-Host "pipx no encontrado. Instalando pipx con pip --user..." -ForegroundColor Yellow
  python -m pip install --user pipx
}

# 2) Asegurar PATH de pipx
Write-Host "Asegurando PATH de pipx..." -ForegroundColor Cyan
python -m pipx ensurepath | Out-Null

# Añadir pipx bin a PATH para esta sesión
$pipxBin = Join-Path $env:USERPROFILE 'AppData\Local\pipx\bin'
if (-not (($env:Path).Split(';') -contains $pipxBin)) {
  $env:Path += ';' + $pipxBin
}

# Añadir ~/.local/bin a PATH para esta sesión (donde pipx deja los shims)
$localBin = Join-Path $env:USERPROFILE '.local\bin'
if (-not (($env:Path).Split(';') -contains $localBin)) {
  $env:Path += ';' + $localBin
}

# 3) Instalar el proyecto (invocar pipx vía python para evitar problemas de PATH)
Write-Host "Instalando/Reinstalando el proyecto con pipx..." -ForegroundColor Cyan
python -m pipx install . --force

Write-Host "\nListo. Puedes ejecutar: catanime" -ForegroundColor Green
Write-Host "Si el comando no se reconoce, cierra y reabre la terminal." -ForegroundColor Yellow

# Comprobación post-instalación: detectar cuál 'catanime' está activo y avisos
$cmd = Get-Command catanime.exe -ErrorAction SilentlyContinue
if ($cmd) {
  $cmdPath = $cmd.Path
  Write-Host "catanime se resuelve a: $cmdPath" -ForegroundColor Cyan
  if ($cmdPath -like '*PythonSoftwareFoundation.Python*Python312*Scripts*') {
    Write-Host "\nAtención: Actualmente se está usando la instalación de pip --user (Windows Store Python), que puede eclipsar la de pipx." -ForegroundColor Yellow
    Write-Host "Solución rápida (dejar esa instalación):" -ForegroundColor Yellow
    Write-Host "  python -m pip install --user cloudscraper" -ForegroundColor Yellow
    Write-Host "\nSolución recomendada (usar pipx y quitar la otra):" -ForegroundColor Yellow
    Write-Host "  python -m pip uninstall catanime-terminal" -ForegroundColor Yellow
    Write-Host "  python -m pipx install . --force" -ForegroundColor Yellow
    Write-Host "\nTras eso, asegúrate de que '%USERPROFILE%\\AppData\\Local\\pipx\\bin' y '%USERPROFILE%\\.local\\bin' están en tu PATH." -ForegroundColor Yellow
  }
} else {
  Write-Host "No se encontró 'catanime' en PATH. Prueba cerrar y reabrir la terminal." -ForegroundColor Yellow
}