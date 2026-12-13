#!/bin/sh
PORT="${PORT:-8000}"

echo "[entrypoint] Starting uvicorn on port ${PORT}..."
exec uvicorn "src.main:app" \
    --host 0.0.0.0 \
    --port "${PORT}" \
    --no-access-log \
    --loop uvloop \
    --http httptools \
    --proxy-headers \
    --log-level debug