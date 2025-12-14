#!/usr/bin/env bash
set -euo pipefail

# Start backend
(
  cd backend
  # Create venv if not exists
  if [ ! -d "venv" ]; then
    python -m venv venv
  fi
  source venv/bin/activate
  pip install -r requirements.txt >/dev/null 2>&1 || pip install -r requirements.txt
  python app.py
) &

# Start frontend
(
  cd frontend
  if [ -f package-lock.json ] || [ -f yarn.lock ] || [ -f pnpm-lock.yaml ]; then
    npm install
  else
    npm install
  fi
  npm run dev
) &

echo "Backend running at http://localhost:5000"
echo "Frontend running at http://localhost:5173"
wait


