#!/usr/bin/env bash
set -euo pipefail

echo "== CatAnime Terminal: Instalación global con pipx =="

# 1) Instalar pipx si no existe
if ! command -v pipx >/dev/null 2>&1; then
  echo "pipx no encontrado. Instalando pipx con pip --user..."
  if command -v python3 >/dev/null 2>&1; then
    python3 -m pip install --user pipx
  else
    python -m pip install --user pipx
  fi
fi

# 2) Asegurar PATH de pipx
if command -v python3 >/dev/null 2>&1; then
  python3 -m pipx ensurepath >/dev/null 2>&1 || true
else
  python -m pipx ensurepath >/dev/null 2>&1 || true
fi

# Asegurar ~/.local/bin para esta sesión
export PATH="$HOME/.local/bin:$PATH"

# 3) Instalar el proyecto
echo "Instalando/Reinstalando el proyecto con pipx..."
if command -v python3 >/dev/null 2>&1; then
  python3 -m pipx install . --force
else
  python -m pipx install . --force
fi

echo "\nListo. Ahora puedes ejecutar: catanime"
echo "Si el comando no se reconoce, abre una nueva terminal para refrescar PATH."