#!/bin/sh
set -e

python - <<'PY'
import socket
import time

from app.core.config import settings

deadline = time.time() + 60
while time.time() < deadline:
    try:
        with socket.create_connection(
            (settings.POSTGRES_HOST, settings.POSTGRES_PORT),
            timeout=2,
        ):
            print("Postgres is available")
            break
    except OSError:
        print("Waiting for Postgres...")
        time.sleep(2)
else:
    raise SystemExit("Postgres did not become available in time")
PY

if [ "${APP_RELOAD:-true}" = "true" ] || [ "${APP_RELOAD:-True}" = "True" ]; then
    exec uvicorn app.main:app --host "${APP_HOST:-0.0.0.0}" --port "${APP_PORT:-8000}" --reload
fi

exec uvicorn app.main:app --host "${APP_HOST:-0.0.0.0}" --port "${APP_PORT:-8000}"
