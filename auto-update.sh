#!/bin/bash
# auto-update.sh — อัพเดต README อัตโนมัติ
# ใช้งาน: ./auto-update.sh [--dry-run]

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="$HOME/.claude/skills"
REGISTRY="$SKILLS_DIR/skills-registry.json"
README_FILE="$SCRIPT_DIR/README.md"
LOG_FILE="$SCRIPT_DIR/.auto-update.log"

DRY_RUN=false
if [[ "$1" == "--dry-run" ]]; then
  DRY_RUN=true
fi

log() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# ─── ดึงข้อมูลจาก registry ──────────────────────────────────
get_stats() {
  python3 -c "
import json
with open('$REGISTRY') as f:
    data = json.load(f)

total = sum(len(info['skills']) for info in data['categories'].values())
print(f'Total Skills: {total}')
print(f'Categories: {len(data[\"categories\"])}')
print(f'Integrations: {len(data.get(\"integrations\", {}).get(\"files\", {}))}')

for cat, info in data['categories'].items():
    print(f'{cat}: {len(info[\"skills\"])}')
"
}

# ─── สร้าง README section จาก registry ────────────────────
generate_readme_section() {
  python3 << 'PYTHON'
import json

with open('/Users/ballbadboy/.claude/skills/skills-registry.json') as f:
    data = json.load(f)

lines = []
lines.append("## Skills ทั้งหมดแยกตามหมวด\n")

for cat, info in data['categories'].items():
    skills = info['skills']
    desc = info.get('description', '')
    lines.append(f"### {cat.upper()} ({len(skills)} skills)")
    lines.append(f"{desc}\n")
    
    for skill in sorted(skills):
        lines.append(f"- `{skill}`")
    lines.append("")

print('\n'.join(lines))
PYTHON
}

# ─── อัพเดต README ─────────────────────────────────────────
update_readme() {
  log "เริ่มอัพเดต README..."
  
  local stats
  stats=$(get_stats)
  
  log "Stats: $stats"
  
  if $DRY_RUN; then
    log "[DRY-RUN] จะอัพเดต README ดังนี้:"
    log "  - Total skills count"
    log "  - Categories section"
    log "  - Last updated timestamp"
    return 0
  fi
  
  # Backup README
  cp "$README_FILE" "$README_FILE.bak"
  
  # Update last updated
  local timestamp
  timestamp=$(date '+%Y-%m-%d %H:%M:%S')
  sed -i '' "s/Last updated:.*/Last updated: $timestamp/" "$README_FILE" 2>/dev/null || \
    sed -i "s/Last updated:.*/Last updated: $timestamp/" "$README_FILE"
  
  log "✅ อัพเดต README เสร็จสิ้น (Last updated: $timestamp)"
}

# ─── Main ────────────────────────────────────────────────────
main() {
  log "=== Auto Update Started ==="
  
  update_readme
  
  log "=== Auto Update Complete ==="
}

main "$@"