# Agency Automations — Workflow Automation Orchestrator

## Description
Central automation hub that connects all agency skills with Slack, Discord, and FlowAccount. Manages scheduled tasks, event-driven notifications, and end-to-end workflow automation.

## Trigger
- `/agency-automations` — View all automation rules
- `/agency-automations --setup` — Initial setup wizard
- `/agency-automations --status` — Check automation health

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  EVENT SOURCES                           │
│  geo-onboarding │ audit │ report-pdf │ client-manager   │
│  implementation │ skill-evolution │ flowaccount-billing  │
└─────────┬───────────────────────────────────┬───────────┘
          │            EVENTS                  │
          ▼                                    ▼
┌─────────────────────────────────────────────────────────┐
│              AGENCY AUTOMATIONS HUB                      │
│                                                          │
│  ┌──────────┐  ┌──────────┐  ┌───────────────────────┐  │
│  │ Scheduler│  │ Event    │  │ Notification          │  │
│  │ (Cron)   │  │ Handler  │  │ Router                │  │
│  └────┬─────┘  └────┬─────┘  └────┬──────────────────┘  │
│       │              │             │                     │
│       ▼              ▼             ▼                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐ │
│  │ Daily    │  │ On       │  │ Slack    │  │ Discord │  │
│  │ Tasks    │  │ Complete │  │ API      │  │ Webhook │  │
│  └──────────┘  └──────────┘  └──────────┘  └─────────┘ │
│                      │                                   │
│                      ▼                                   │
│               ┌──────────┐                               │
│               │FlowAcct  │                               │
│               │ API      │                               │
│               └──────────┘                               │
└─────────────────────────────────────────────────────────┘
```

## Initial Setup

```
/agency-automations --setup
```

**Step 1: ตรวจสอบ credentials**
```
Checking integrations...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Slack Bot Token      — Connected (workspace: your-agency)
✅ Discord Webhooks     — 8 webhooks configured
✅ FlowAccount API      — Connected (Pro plan)
⬜ Email (Gmail/SMTP)   — Not configured (optional)

All required integrations are ready!
```

**Step 2: ตั้งค่า automation rules**
```
Enable automation rules:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[✅] Daily dashboard (8:00 AM) → Slack #dashboard + Discord #dashboard
[✅] Daily standup (9:00 AM) → Slack #standup + Discord #standup
[✅] New client notification → Slack #new-clients + Discord #new-clients
[✅] Sprint update notification → Slack #sprint-updates + Discord #sprint-updates
[✅] Deliverable ready → Slack #deliverables + Discord #deliverables (with PDF)
[✅] Client alert escalation → Slack #client-alerts + Discord #alerts
[✅] Invoice created → Slack #billing + Discord #billing
[✅] Payment received → Slack #billing + Discord #billing
[✅] Overdue reminder (auto) → Slack #billing + Client email
[✅] Score improvement celebration → Discord #wins
[✅] Auto-invoice on milestone → FlowAccount (with confirmation)
[✅] Weekly agency summary (Monday 8AM) → Slack #dashboard

All rules enabled!
```

## Automation Rules

### Rule 1: Daily Dashboard (Scheduled)
**Schedule:** Every day at 8:00 AM
**Actions:**
1. Run `client-manager --dashboard` (internal)
2. Check all client health scores
3. Check overdue invoices from FlowAccount
4. Check today's deadlines from implementation plans
5. Send summary → Slack `#agency-dashboard` + Discord `#dashboard`

### Rule 2: Daily Standup (Scheduled)
**Schedule:** Every day at 9:00 AM
**Actions:**
1. List today's tasks from all active implementation plans
2. Check overdue items
3. List upcoming deadlines (3 days)
4. Send → Slack `#team-standup` + Discord `#standup`

### Rule 3: Weekly Agency Summary (Scheduled)
**Schedule:** Monday 8:00 AM
**Actions:**
1. Run `client-manager --agency-report`
2. Summarize: clients active, MRR, tasks completed, scores improved
3. FlowAccount: weekly revenue collected
4. Send → Slack `#agency-dashboard`

### Rule 4: New Client (Event-driven)
**Trigger Event:** `onboarding.complete`
**Actions:**
1. Notify → Slack `#new-clients` + Discord `#new-clients`
2. Create contact in FlowAccount
3. Create Setup Fee invoice (pending confirmation)
4. Add to client-manager pipeline

### Rule 5: Audit Complete (Event-driven)
**Trigger Event:** `audit.complete`
**Actions:**
1. Notify → Slack `#deliverables`
2. Auto-generate implementation plan
3. Suggest invoice creation → Slack `#billing`

### Rule 6: Report Ready (Event-driven)
**Trigger Event:** `report.generated`
**Actions:**
1. Upload PDF → Slack `#deliverables` + Discord `#deliverables`
2. Update client-manager log
3. Check if milestone invoice should be created

### Rule 7: Client Alert (Event-driven)
**Trigger Event:** `client.health_changed` (to 🟡 or 🔴)
**Actions:**
1. Alert → Slack `#client-alerts` + Discord `#alerts`
2. Tag client owner
3. Create action item in implementation plan

### Rule 8: Score Improvement (Event-driven)
**Trigger Event:** `score.improved` (>10 points)
**Actions:**
1. Celebrate → Discord `#wins`
2. Update client-manager
3. Suggest client communication

### Rule 9: Invoice Overdue (Scheduled Check)
**Schedule:** Daily at 10:00 AM
**Actions:**
1. Check FlowAccount for overdue invoices
2. Day 1 overdue: Reminder → Slack `#billing`
3. Day 3 overdue: Flag client 🟡 + alert team
4. Day 7 overdue: Flag client 🔴 + escalate
5. Day 14 overdue: Send client email reminder

### Rule 10: Monthly Retainer Auto-Invoice (Scheduled)
**Schedule:** 1st of every month
**Actions:**
1. List all clients with active retainers
2. Create invoices in FlowAccount (pending confirmation)
3. Send summary → Slack `#billing`

## Event System

### Emitting Events (for skill developers)
Each skill should emit events when key actions complete:

```python
def emit_event(event_type, data):
    """Emit an event for the automation system."""
    event = {
        "type": event_type,
        "timestamp": datetime.now().isoformat(),
        "data": data
    }

    # Save to event log
    event_log_path = os.path.expanduser("~/.claude/skills/_events/event-log.jsonl")
    os.makedirs(os.path.dirname(event_log_path), exist_ok=True)
    with open(event_log_path, "a") as f:
        f.write(json.dumps(event) + "\n")

    # Process automations
    process_automation_rules(event)
```

### Event Types
```
onboarding.complete     — Client onboarding finished
audit.complete          — Full audit finished
audit.quick             — Quick audit finished
report.generated        — PDF/Markdown report created
implementation.updated  — Sprint progress updated
implementation.sprint_complete — Sprint finished
client.health_changed   — Client health score changed
score.improved          — Client score improved
score.declined          — Client score declined
invoice.created         — Invoice created in FlowAccount
invoice.paid            — Payment received
invoice.overdue         — Invoice past due date
engagement.started      — New engagement started
engagement.renewed      — Client renewed
bug.logged              — Bug reported
lesson.learned          — New lesson captured
```

## Configuration File

Saved at `~/.claude/skills/_automations/config.json`:
```json
{
  "version": "1.0",
  "timezone": "Asia/Bangkok",
  "integrations": {
    "slack": {
      "enabled": true,
      "bot_token_env": "SLACK_BOT_TOKEN",
      "channels": {
        "dashboard": "#agency-dashboard",
        "alerts": "#client-alerts",
        "new_clients": "#new-clients",
        "deliverables": "#deliverables",
        "sprints": "#sprint-updates",
        "standup": "#team-standup",
        "billing": "#billing"
      }
    },
    "discord": {
      "enabled": true,
      "webhook_env_prefix": "DISCORD_WEBHOOK_",
      "channels": {
        "dashboard": "DASHBOARD",
        "alerts": "ALERTS",
        "new_clients": "NEW_CLIENTS",
        "deliverables": "DELIVERABLES",
        "sprints": "SPRINTS",
        "standup": "STANDUP",
        "billing": "BILLING",
        "wins": "WINS"
      }
    },
    "flowaccount": {
      "enabled": true,
      "api_key_env": "FLOWACCOUNT_API_KEY",
      "company_id_env": "FLOWACCOUNT_COMPANY_ID",
      "auto_invoice": true,
      "default_due_days": 30,
      "vat_rate": 7
    }
  },
  "schedules": {
    "daily_dashboard": {"time": "08:00", "enabled": true},
    "daily_standup": {"time": "09:00", "enabled": true},
    "overdue_check": {"time": "10:00", "enabled": true},
    "weekly_summary": {"day": "monday", "time": "08:00", "enabled": true},
    "monthly_retainer": {"day_of_month": 1, "time": "09:00", "enabled": true}
  },
  "rules": {
    "new_client_notify": true,
    "audit_complete_notify": true,
    "report_ready_notify": true,
    "report_ready_upload_pdf": true,
    "alert_escalation": true,
    "score_celebration_threshold": 10,
    "auto_invoice_on_milestone": true,
    "overdue_escalation_days": [1, 3, 7, 14]
  }
}
```

## End-to-End Workflow Example

### ลูกค้าใหม่: จาก Onboarding ถึง Invoice

```
① /geo-onboarding
   → Event: onboarding.complete
   → Auto: Notify Slack #new-clients + Discord #new-clients
   → Auto: Create FlowAccount contact
   → Auto: Create Setup Fee invoice (confirm)

② /geo-audit https://client.com
   → Event: audit.complete
   → Auto: Notify Slack #deliverables
   → Auto: Suggest implementation plan

③ /implementation-orchestrator --client slug
   → Sprint plan created
   → Auto: Notify Slack #sprint-updates

④ /geo-report-pdf --lang both
   → Event: report.generated
   → Auto: Upload PDF to Slack #deliverables + Discord
   → Auto: Create Audit invoice (confirm)
   → Auto: Update client-manager

⑤ Execute Sprint 0 tasks...
   → /implementation-orchestrator --update
   → Event: implementation.updated
   → Auto: Notify Discord #sprint-updates

⑥ Monthly re-audit shows improvement
   → Event: score.improved (+20 points)
   → Auto: Celebrate in Discord #wins 🎉
   → Auto: Notify Slack #deliverables

⑦ 1st of next month
   → Auto: Create Monthly Retainer invoice
   → Auto: Notify Slack #billing
```

## Commands

```
/agency-automations                  ← View all rules
/agency-automations --setup          ← Initial setup wizard
/agency-automations --status         ← Integration health check
/agency-automations --enable [rule]  ← Enable a rule
/agency-automations --disable [rule] ← Disable a rule
/agency-automations --logs           ← View recent events
/agency-automations --test           ← Send test notifications to all channels
```
