#!/usr/bin/env bash
set -e

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LOG_DIR="/tmp/my-oj-logs"
mkdir -p "$LOG_DIR"

start_service() {
  local name="$1"
  local dir="$2"
  local port="$3"
  local pidfile="$LOG_DIR/${name}.pid"

  if [ -f "$pidfile" ] && kill -0 "$(cat "$pidfile")" 2>/dev/null; then
    echo "[$name] already running on port $port (pid $(cat "$pidfile"))"
    return 0
  fi

  if [ ! -f "$dir/oj.py" ]; then
    echo "[$name] skipped: $dir/oj.py not found"
    return 0
  fi

  nohup python3 "$dir/oj.py" serve --host 0.0.0.0 --port "$port" \
    >"$LOG_DIR/${name}.log" 2>&1 &
  echo $! >"$pidfile"
  echo "[$name] started on port $port (pid $!)"
}

start_service "c-oj" "$ROOT/c-oj-platform" 8081
start_service "cpp-oj" "$ROOT/cpp-oj-platform" 8082
