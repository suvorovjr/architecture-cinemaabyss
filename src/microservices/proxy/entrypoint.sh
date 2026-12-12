#!/bin/sh
echo "[entrypoint] Starting uvicorn..."
exec uvicorn "src.main:app" \
    --host 0.0.0.0 \
    --port 8000 \
    --no-access-log \
    --loop uvloop \
    --http httptools \
    --proxy-headers \
    --log-level debug