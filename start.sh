#!/bin/bash
cd "$(dirname "$0")"
PY=python3
if python3 -m venv venv 2>/dev/null; then
  PY=venv/bin/python
fi
if ! $PY -c 'import httpx' 2>/dev/null; then
  $PY -m pip install -r requirements.txt 2>/dev/null || pip3 install --break-system-packages -r requirements.txt
fi
echo "STORMY FX start ho raha hai... logs: bot.log"
while true; do
  $PY runall.py >> bot.log 2>&1
  echo "--- bot band hua, 5 sec me restart ---" >> bot.log
  sleep 5
done
