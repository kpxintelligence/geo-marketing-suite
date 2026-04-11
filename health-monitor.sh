#!/bin/bash
# health-monitor.sh — เช็คสถานะ skills อัตโนมัติ
# ใช้งาน: ./health-monitor.sh [--notify]

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="$HOME/.claude/skills"
REGISTRY="$SKILLS_DIR/skills-registry.json"
LOG_FILE="$SCRIPT_DIR/.health-monitor.log"
STATUS_FILE="$SCRIPT_DIR/.health-status.json"

NOTIFY=true
if [[ "$1" == "--no-notify" ]]; then
  NOTIFY=false
fi

log() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# ─── เช็ค doctor ────────────────────────────────────────────
run_doctor() {
  cd "$SCRIPT_DIR"
  ./skill-manager.sh doctor 2>&1 | tee -a "$LOG_FILE"
}

# ─── บันทึกสถานะ ────────────────────────────────────────────
save_status() {
  local status="$1"
  local timestamp
  timestamp=$(date '+%Y-%m-%d %H:%M:%S')
  
  python3 -c "
import json
import sys
from datetime import datetime

data = {
    'timestamp': '$timestamp',
    'status': '$status',
    'skills_dir': '$SKILLS_DIR',
    'registry': '$REGISTRY'
}

try:
    with open('$STATUS_FILE', 'w') as f:
        json.dump(data, f, indent=2)
except Exception as e:
    print(f'Error saving status: {e}', file=sys.stderr)
"
}

# ─── Notify ────────────────────────────────────────────────
notify() {
  local status="$1"
  local message="$2"
  
  if ! $NOTIFY; then
    return 0
  fi
  
  # ส่ง notification (macOS notification center)
  if command -v osascript &> /dev/null; then
    osascript -e "display notification \"$message\" with title \"Skills Health\""
  fi
}

# ─── Main ────────────────────────────────────────────────────
main() {
  log "=== Health Monitor Started ==="
  
  log "Running doctor check..."
  local output
  output=$(run_doctor)
  
  if echo "$output" | grep -q "✅ ทุก skill พร้อมใช้งาน"; then
    log "✅ Health check passed"
    save_status "healthy"
    notify "healthy" "All skills verified"
  else
    log "⚠️ Health issues found"
    save_status "issues"
    notify "issues" "Check health-monitor.log"
  fi
  
  log "=== Health Monitor Complete ==="
}

main "$@"