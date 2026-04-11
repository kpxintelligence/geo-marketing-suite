#!/bin/bash
# setup-auto.sh — ตั้งค่า automation ด้วย crontab
# ใช้งาน: ./setup-auto.sh [interval]
#  interval: daily, hourly, custom

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CRON_LABEL="geo-marketing-suite-auto"

# ─── ลบ crontab เก่า ────────────────────────────────────────
remove_old_crons() {
  # ลบ lines ที่มี label เดียวกัน
  crontab -l 2>/dev/null | grep -v "$CRON_LABEL" | crontab -
  echo "✅ Removed old crons for $CRON_LABEL"
}

# ─── ตั้ง daily cron ─────────────────────────────────────
setup_daily() {
  remove_old_crons
  
  # ทุกวัน 6:00 น.
  (crontab -l 2>/dev/null; echo "0 6 * * * cd $SCRIPT_DIR && ./health-monitor.sh --no-notify >> $SCRIPT_DIR/.cron-daily.log 2>&1 # $CRON_LABEL") | crontab -
  
  # ทุกวัน 6:30 น. — auto update README
  (crontab -l 2>/dev/null; echo "30 6 * * * cd $SCRIPT_DIR && ./auto-update.sh >> $SCRIPT_DIR/.cron-update.log 2>&1 # $CRON_LABEL") | crontab -
  
  echo "✅ Daily cron setup:"
  echo "   6:00  - health-monitor.sh"
  echo "   6:30  - auto-update.sh"
}

# ─── ตั้ง hourly cron ──────────────────────────────────────
setup_hourly() {
  remove_old_crons
  
  # ทุกชั่วโมง
  (crontab -l 2>/dev/null; echo "0 * * * * cd $SCRIPT_DIR && ./health-monitor.sh --no-notify >> $SCRIPT_DIR/.cron-hourly.log 2>&1 # $CRON_LABEL") | crontab -
  
  echo "✅ Hourly cron setup:"
  echo "   Every hour - health-monitor.sh"
}

# ─── ตั้ง custom cron ─────────────────────────────────────
setup_custom() {
  local schedule="$1"
  
  remove_old_crons
  
  (crontab -l 2>/dev/null; echo "$schedule cd $SCRIPT_DIR && ./health-monitor.sh --no-notify >> $SCRIPT_DIR/.cron-custom.log 2>&1 # $CRON_LABEL") | crontab -
  
  echo "✅ Custom cron setup: $schedule"
}

# ─── แสดง crontabs ─────────────────────────────────────────
show_crons() {
  echo ""
  echo "Current crontabs for $CRON_LABEL:"
  crontab -l 2>/dev/null | grep "$CRON_LABEL" || echo "  (none)"
  echo ""
}

# ─── ช่วยเหลือ ─────────────────────────────────────────
show_help() {
  echo ""
  echo "Usage: $0 [daily|hourly|custom] [schedule]"
  echo ""
  echo "Options:"
  echo "  daily              ตั้ง daily cron (6:00 health, 6:30 update)"
  echo "  hourly            ตั้ง hourly cron"
  echo "  custom <schedule> ตั้ง custom cron (เช่น '0 */2 * * *' = ทุก 2 ชั่วโมง)"
  echo "  show              แสดง crontabs ปัจจุบัน"
  echo "  remove           ลบ crontabs ทั้งหมด"
  echo ""
  echo "Examples:"
  echo "  $0 daily"
  echo "  $0 hourly"
  echo "  $0 custom '0 */2 * * *'"
  echo "  $0 show"
  echo "  $0 remove"
  echo ""
}

# ─── Main ───────────────────────────────────────��────────────
main() {
  local command="${1:-help}"
  
  case "$command" in
    daily)
      setup_daily
      show_crons
      ;;
    hourly)
      setup_hourly
      show_crons
      ;;
    custom)
      local schedule="${2:-0 * * * *}"
      setup_custom "$schedule"
      show_crons
      ;;
    show)
      show_crons
      ;;
    remove)
      remove_old_crons
      echo "✅ Removed all crontabs"
      ;;
    help|--help|-h)
      show_help
      ;;
    *)
      echo "Unknown command: $command"
      show_help
      exit 1
      ;;
  esac
}

main "$@"