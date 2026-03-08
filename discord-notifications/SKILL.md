# Discord Notifications — Internal Team Communication

## Description
Discord integration for internal team coordination using webhooks. Sends sprint updates, task assignments, daily standups, and team alerts. Ideal for teams already using Discord for day-to-day communication.

## Trigger
- `/discord-notifications` — View/manage notification settings
- Auto-triggered by other skills when events occur

## Prerequisites

### Discord Server Setup

1. **Create Server** (or use existing)
2. **Create Channels:**

```
📋 AGENCY
├── #dashboard          ← Daily summary
├── #alerts             ← At-risk clients
├── #billing            ← Invoice notifications

📊 CLIENTS
├── #new-clients        ← Onboarding notifications
├── #deliverables       ← Reports + files
├── #sprint-updates     ← Sprint progress

👥 TEAM
├── #standup            ← Daily tasks + deadlines
├── #general            ← Team chat
└── #wins               ← Celebrations + milestones
```

3. **Create Webhooks** (per channel):
   - Channel Settings → Integrations → Webhooks → New Webhook
   - Copy Webhook URL for each channel

4. **Save Webhook URLs:**
   ```bash
   cat >> ~/.claude/skills/.env << 'EOF'
   DISCORD_WEBHOOK_DASHBOARD=https://discord.com/api/webhooks/xxx/yyy
   DISCORD_WEBHOOK_ALERTS=https://discord.com/api/webhooks/xxx/yyy
   DISCORD_WEBHOOK_NEW_CLIENTS=https://discord.com/api/webhooks/xxx/yyy
   DISCORD_WEBHOOK_DELIVERABLES=https://discord.com/api/webhooks/xxx/yyy
   DISCORD_WEBHOOK_SPRINTS=https://discord.com/api/webhooks/xxx/yyy
   DISCORD_WEBHOOK_STANDUP=https://discord.com/api/webhooks/xxx/yyy
   DISCORD_WEBHOOK_BILLING=https://discord.com/api/webhooks/xxx/yyy
   DISCORD_WEBHOOK_WINS=https://discord.com/api/webhooks/xxx/yyy
   EOF
   ```

## Notification Types

### 1. New Client Onboarding
**Channel:** `#new-clients`
**Embed Color:** `#2563EB` (Brand Blue)
```json
{
  "embeds": [{
    "title": "🆕 ลูกค้าใหม่: [Business Name]",
    "color": 2457579,
    "fields": [
      {"name": "🌐 Website", "value": "[url]", "inline": true},
      {"name": "📋 Services", "value": "GEO + Marketing", "inline": true},
      {"name": "🏷️ Domain", "value": "Medical_Wellness", "inline": true},
      {"name": "📊 Baseline Score", "value": "38/100", "inline": true},
      {"name": "👤 Owner", "value": "@team-member", "inline": true},
      {"name": "📅 Start Date", "value": "2026-03-09", "inline": true}
    ],
    "footer": {"text": "GEO + Marketing Agency Suite"}
  }]
}
```

### 2. Sprint Updates
**Channel:** `#sprint-updates`
**Embed Color:** `#059669` (Green) or `#DC2626` (Red if behind)
```
📊 Sprint Update: [Client Name]
━━━━━━━━━━━━━━━━━━━━━━━
Sprint 1: Foundation
▓▓▓▓▓▓▓░░░ 70%
✅ 7/10 tasks completed

Recently Done:
• ✅ Organization schema added
• ✅ robots.txt updated
• ✅ llms.txt created

Up Next:
• ⬜ Content E-E-A-T optimization
• ⬜ Platform-specific fixes
```

### 3. Deliverable Ready
**Channel:** `#deliverables`
```
📄 Report Ready: [Client Name]
━━━━━━━━━━━━━━━━━━━━━━━
Type: GEO Performance Report
Score: 58/100 (+20 from baseline 🎉)
File: GEO-REPORT-beauty-plus.pdf
Status: ✅ Ready to send to client
```

### 4. Client Alerts
**Channel:** `#alerts`
**Embed Color:** `#DC2626` (Red)
```
🚨 CLIENT ALERT
━━━━━━━━━━━━━━━━━━━━━━━
Client: [Name]
Issue: Deliverable overdue (5 days)
Last Contact: 12 days ago
Health: 🔴 Critical

Action Required: @owner review immediately
```

### 5. Daily Standup
**Channel:** `#standup`
```
☀️ Good Morning Team — [Date]
━━━━━━━━━━━━━━━━━━━━━━━

🔴 Overdue:
  • Beauty Plus — Monthly report (2 days)

📅 Due Today:
  • ABC Clinic — Sprint 1 review
  • XYZ Hotel — Schema delivery

📅 This Week:
  • Beauty Plus — Sprint 2 kickoff (Wed)
  • New prospect call (Thu 14:00)

💰 Billing:
  • 2 invoices pending (฿85,000)
  • 1 invoice overdue (฿25,000)
```

### 6. Win Celebrations
**Channel:** `#wins`
**Trigger:** When client score improves significantly (>10 points)
```
🎉 WIN: [Client Name] Score Up!
━━━━━━━━━━━━━━━━━━━━━━━
📈 GEO Score: 38 → 62 (+24 points!)
📅 Timeline: 4 weeks
🏆 Biggest Improvement: AI Citability (+35)

Key Actions That Worked:
• Added Organization + LocalBusiness schema
• Created llms.txt
• Opened AI crawler access
• Published 5 new FAQ pages

Great work team! 🚀
```

### 7. Daily Dashboard
**Channel:** `#dashboard`
```
📊 Agency Dashboard — [Date]
━━━━━━━━━━━━━━━━━━━━━━━
👥 Active: 8  |  🟢 5  🟡 2  🔴 1
💰 MRR: ฿320,000
📄 Pending: 3 invoices (฿95,000)
📋 Tasks Today: 12
⚠️ Alerts: 2
```

## Implementation

### Sending Discord Webhook Messages
```python
import requests
import json
import os

def send_discord_message(webhook_env_key, content=None, embeds=None, username="Agency Bot"):
    """Send message via Discord webhook."""
    webhook_url = os.environ.get(webhook_env_key)
    if not webhook_url:
        print(f"⚠️ {webhook_env_key} not set in ~/.claude/skills/.env")
        return None

    payload = {"username": username}
    if content:
        payload["content"] = content
    if embeds:
        payload["embeds"] = embeds

    response = requests.post(webhook_url, json=payload)
    return response.status_code == 204

def send_discord_embed(webhook_env_key, title, description, color=0x2563EB, fields=None):
    """Send a rich embed message."""
    embed = {
        "title": title,
        "description": description,
        "color": color,
        "timestamp": datetime.utcnow().isoformat(),
        "footer": {"text": "GEO + Marketing Agency Suite"}
    }
    if fields:
        embed["fields"] = fields

    return send_discord_message(webhook_env_key, embeds=[embed])

# Color constants
COLOR_GREEN = 0x059669
COLOR_YELLOW = 0xD97706
COLOR_RED = 0xDC2626
COLOR_BLUE = 0x2563EB
COLOR_PURPLE = 0x7C3AED
```

### Upload File to Discord
```python
def upload_discord_file(webhook_env_key, filepath, content=None):
    """Upload a file (PDF report) via Discord webhook."""
    webhook_url = os.environ.get(webhook_env_key)
    if not webhook_url:
        return None

    with open(filepath, 'rb') as f:
        payload = {}
        if content:
            payload["content"] = content

        response = requests.post(
            webhook_url,
            data=payload,
            files={"file": (os.path.basename(filepath), f)}
        )
    return response.status_code == 200
```

## Commands

```
/discord-notifications test            ← Send test embed to #dashboard
/discord-notifications status          ← Show webhook settings
/discord-notifications mute [client]   ← Mute client notifications
/discord-notifications unmute [client] ← Unmute
```

## Integration Points
Called automatically by:
- `geo-onboarding` / `market-onboarding` → #new-clients
- `implementation-orchestrator --update` → #sprint-updates
- `geo-report-pdf` / `market report-pdf` → #deliverables (with file upload)
- `client-manager --alerts` → #alerts
- `flowaccount-billing` → #billing
- Score improvement detected → #wins
- Daily cron → #dashboard + #standup
