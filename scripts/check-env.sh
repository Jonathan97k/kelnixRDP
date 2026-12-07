#!/usr/bin/env sh
set -eu
command -v docker >/dev/null 2>&1 || { echo "Docker is required"; exit 1; }
[ -f .env ] || { echo "Missing .env; run: cp .env.example .env"; exit 1; }
echo "Environment looks ready. Start with: docker compose up --build"
