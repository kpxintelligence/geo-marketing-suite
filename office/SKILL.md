---
name: office
description: >
  Star Office UI — pixel-art dashboard ที่แสดงสถานะการทำงานของ Claude Code แบบ real-time
  เป็นตัวละคร pixel-art ในออฟฟิศ ใช้คำสั่ง /office เพื่อจัดการ: เปิด/ปิด server,
  ดูสถานะ, เปลี่ยน state, เปิด dashboard ในเบราว์เซอร์
  ใช้เมื่อผู้ใช้พิมพ์: /office, star office, pixel office, ออฟฟิศ, เปิดออฟฟิศ,
  office status, office start, office stop
allowed-tools: Bash, Read, Write, Edit
---

# Star Office UI — Claude Code Integration Skill

> Pixel-art dashboard ที่ทำให้เห็น Claude ทำงานแบบ real-time ผ่านตัวละครน่ารักในออฟฟิศ

---

## Installation Path

- **Project**: `/Users/ballbadboy/Downloads/Tech-Dev/Star-Office-UI/`
- **Backend**: `/Users/ballbadboy/Downloads/Tech-Dev/Star-Office-UI/backend/app.py`
- **State file**: `/Users/ballbadboy/Downloads/Tech-Dev/Star-Office-UI/state.json`
- **Hook (PreToolUse)**: `/Users/ballbadboy/.claude/star-office-hook.sh`
- **Hook (Stop/Idle)**: `/Users/ballbadboy/.claude/star-office-idle.sh`
- **Dashboard URL**: `http://127.0.0.1:19000`
- **API Port**: `19000`

---

## Commands

When user types `/office`, show available commands and current status:

### `/office` (no args) — Show status & menu
1. Check if backend is running: `curl -s http://127.0.0.1:19000/health`
2. Get current state: `curl -s http://127.0.0.1:19000/status`
3. Display status summary with these options:
   - `start` — เปิด server
   - `stop` — ปิด server
   - `open` — เปิด dashboard ในเบราว์เซอร์
   - `status` — ดูสถานะปัจจุบัน
   - `set <state>` — เปลี่ยนสถานะ (idle/writing/researching/executing/syncing/error)
   - `logs` — ดู server logs

### `/office start` — Start backend server
```bash
cd /Users/ballbadboy/Downloads/Tech-Dev/Star-Office-UI/backend && python3 app.py &>/tmp/star-office.log &
```
Then verify with health check and open browser.

### `/office stop` — Stop backend server
```bash
pkill -f "python3 app.py" 2>/dev/null
```

### `/office open` — Open dashboard in browser
```bash
open http://127.0.0.1:19000
```

### `/office status` — Show detailed status
- Server health
- Current state + detail
- Office name
- Last updated timestamp

### `/office set <state>` — Manually set state
Valid states: `idle`, `writing`, `researching`, `executing`, `syncing`, `error`
```bash
curl -s -X POST http://127.0.0.1:19000/set_state \
  -H "Content-Type: application/json" \
  -d '{"state": "<state>", "detail": "<description>"}'
```

### `/office logs` — View server logs
```bash
tail -20 /tmp/star-office.log
```

---

## State Mapping (Claude Code → Star Office)

| Claude Code Tool | Star Office State | ตัวละครทำอะไร |
|---|---|---|
| Read, Grep, Glob, WebFetch, WebSearch | `researching` | ค้นคว้าข้อมูล |
| Edit, Write, NotebookEdit | `writing` | เขียนงาน |
| Bash | `executing` | รันคำสั่ง |
| Agent, Skill | `syncing` | ซิงค์/ประสานงาน |
| Claude หยุดตอบ (Stop) | `idle` | พักผ่อน |

---

## API Reference

| Endpoint | Method | Purpose |
|---|---|---|
| `/health` | GET | Health check |
| `/status` | GET | Get current state |
| `/set_state` | POST | Update state (body: `{state, detail}`) |
| `/agents` | GET | List connected agents |
| `/agent-push` | POST | Remote agent push (needs joinKey) |

---

## Hooks Configuration

Hooks are configured in `~/.claude/settings.json` under the `hooks` key:

- **PreToolUse** → `star-office-hook.sh` (async, maps tool → state)
- **Stop** → `star-office-idle.sh` (async, resets to idle)

---

## Troubleshooting

1. **Server ไม่ตอบ**: Check if process is running with `pgrep -f "python3 app.py"`
2. **Hook ไม่ทำงาน**: Verify scripts are executable `ls -la ~/.claude/star-office-*.sh`
3. **Port conflict**: Change port with `export STAR_BACKEND_PORT=19001`
4. **State ค้าง**: Backend มี auto-idle TTL 300 วินาที จะกลับ idle เอง

---

## Display Format

When showing status, use this format:

```
🏢 Star Office UI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📡 Server:  ✅ Running (port 19000)
🎭 State:   writing ✍️
📝 Detail:  Writing: Edit
🕐 Updated: 2026-03-12T11:12:01
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Commands: start | stop | open | status | set <state> | logs
```


---

## Auto-Evolution Protocol (MANDATORY)

**This skill participates in the agency-wide self-learning system.**
**Follow `~/.claude/skills/_evolution/auto-learn.md` for the full protocol.**

### BEFORE starting work:
1. Read `~/.claude/skills/_evolution/memory.md` — apply Critical Rules
2. Read `~/.claude/skills/_evolution/patterns/what-works.md` — use proven patterns
3. Read `~/.claude/skills/_evolution/patterns/anti-patterns.md` — avoid known failures

### AFTER completing work:
1. Update `~/.claude/skills/_evolution/engagement-counter.md` — increment counter, log this engagement
2. If bugs/lessons/patterns discovered → append to appropriate file in `~/.claude/skills/_evolution/`
3. If counter hits 10-interval → auto-generate mini-retrospective
4. If counter hits 30-interval → propose self-improvement to user
