# Slack Notifications — Agency Communication Hub

## Description
Slack integration for agency team coordination and client communication. Sends automated notifications for new clients, sprint updates, deliverable completions, deadline reminders, and alert escalations.

## Trigger
- `/slack-notifications` — View/manage notification settings
- Auto-triggered by other skills when events occur

## Prerequisites

### Slack App Setup
1. Go to https://api.slack.com/apps → Create New App
2. Choose "From scratch" → Name: "GEO Agency Bot" → Select workspace
3. Go to OAuth & Permissions → Add Bot Token Scopes:
   - `chat:write` — Send messages
   - `chat:write.public` — Send to any public channel
   - `files:write` — Upload files (PDF reports)
   - `channels:read` — List channels
4. Install to Workspace → Copy **Bot User OAuth Token** (`xoxb-...`)
5. Save token:
   ```bash
   echo 'SLACK_BOT_TOKEN=xoxb-your-token-here' >> ~/.claude/skills/.env
   ```

### Recommended Channel Structure
```
#agency-dashboard      ← Daily client health summary
#client-alerts         ← 🔴🟡 At-risk client alerts
#new-clients           ← New onboarding notifications
#deliverables          ← Report/deliverable completion
#sprint-updates        ← Sprint progress + changes
#team-standup          ← Daily standup reminders
#billing               ← Invoice created/paid/overdue
```

## Notification Types

### 1. New Client Onboarding
**Trigger:** After `/geo-onboarding` or `/market-onboarding` completes
**Channel:** `#new-clients`
**Message Format:**
```
🆕 ลูกค้าใหม่: [Business Name]
━━━━━━━━━━━━━━━━━━━━━━━
🌐 URL: [url]
📋 Services: [GEO / Marketing / Both]
🏷️ Domain: [Medical / Pet Care / Dining / Real Estate / Other]
📊 Baseline Score: [score]/100
👤 Owner: [team member]
📅 Start Date: [date]

Quick Links:
• Profile: clients/[slug]/profile.md
• Baseline: clients/[slug]/baseline-audit.md
```

### 2. Sprint Updates
**Trigger:** After `/implementation-orchestrator --update`
**Channel:** `#sprint-updates`
**Message Format:**
```
📊 Sprint Update: [Client Name]
━━━━━━━━━━━━━━━━━━━━━━━
Sprint [N]: [Sprint Name]
✅ Completed: [X] tasks
⏳ In Progress: [Y] tasks
⬜ Remaining: [Z] tasks
Progress: [███████░░░] 70%

Next Actions:
• [Task 1]
• [Task 2]
```

### 3. Deliverable Completion
**Trigger:** After `/geo-report-pdf` or `/market report-pdf` completes
**Channel:** `#deliverables`
**Message Format:**
```
📄 Report Ready: [Client Name]
━━━━━━━━━━━━━━━━━━━━━━━
📊 Type: [GEO Report / Marketing Report]
📈 Score: [score]/100 ([+/-change] from baseline)
📎 File: [filename.pdf]
📧 Status: Ready to send

[Upload PDF file to thread]
```

### 4. Client Alerts
**Trigger:** When `/client-manager --alerts` detects issues
**Channel:** `#client-alerts`
**Message Format:**
```
🔴 ALERT: [Client Name] — [Issue]
━━━━━━━━━━━━━━━━━━━━━━━
⚠️ Issue: [Deliverable overdue / No communication / Score dropped / Invoice overdue]
📅 Last Activity: [date]
👤 Owner: [team member]
🔧 Suggested Action: [action]

@[owner] Please review immediately
```

### 5. Deadline Reminders
**Trigger:** Daily check at 9:00 AM
**Channel:** `#team-standup`
**Message Format:**
```
📅 Today's Deadlines
━━━━━━━━━━━━━━━━━━━━━━━
🔴 Overdue:
  • [Client A] — Monthly report (2 days late)

🟡 Due Today:
  • [Client B] — Sprint 1 deliverables
  • [Client C] — Schema implementation

🟢 Upcoming (3 days):
  • [Client D] — Quarterly review
```

### 6. Billing Notifications
**Trigger:** After FlowAccount invoice events
**Channel:** `#billing`
**Message Format:**
```
💰 Invoice Created: [Client Name]
━━━━━━━━━━━━━━━━━━━━━━━
📄 Invoice #: [number]
💵 Amount: ฿[amount]
📅 Due Date: [date]
📋 Items: [GEO Audit, Monthly Retainer, etc.]
🔗 FlowAccount: [link]
```

### 7. Daily Dashboard
**Trigger:** Daily at 8:00 AM
**Channel:** `#agency-dashboard`
**Message Format:**
```
📊 Agency Dashboard — [Date]
━━━━━━━━━━━━━━━━━━━━━━━
👥 Active Clients: [N]
🟢 Healthy: [X]  🟡 Watch: [Y]  🔴 At-risk: [Z]

💰 MRR: ฿[amount]
📄 Pending Invoices: [N] (฿[total])

📋 Today's Tasks:
  • [Task 1] — [Client A]
  • [Task 2] — [Client B]

⚠️ Alerts: [N] issues need attention
```

## Implementation

### Sending Messages via Slack API
```python
import requests
import json

def send_slack_message(channel, text, blocks=None, thread_ts=None):
    """Send a message to Slack channel."""
    token = os.environ.get('SLACK_BOT_TOKEN')
    if not token:
        print("⚠️ SLACK_BOT_TOKEN not set in ~/.claude/skills/.env")
        return None

    payload = {
        "channel": channel,
        "text": text,  # Fallback text
    }
    if blocks:
        payload["blocks"] = blocks
    if thread_ts:
        payload["thread_ts"] = thread_ts

    response = requests.post(
        "https://slack.com/api/chat.postMessage",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        json=payload
    )
    return response.json()

def upload_slack_file(channel, filepath, title=None, comment=None):
    """Upload a file (PDF report) to Slack."""
    token = os.environ.get('SLACK_BOT_TOKEN')

    with open(filepath, 'rb') as f:
        response = requests.post(
            "https://slack.com/api/files.upload",
            headers={"Authorization": f"Bearer {token}"},
            data={
                "channels": channel,
                "title": title or os.path.basename(filepath),
                "initial_comment": comment or ""
            },
            files={"file": f}
        )
    return response.json()
```

### Using Zapier MCP (Alternative)
If Slack MCP tools are available via Zapier integration, use those instead:
```
# Available Zapier Slack tools:
- gmail_send_email (for email notifications)
- Use Zapier webhooks to trigger Slack messages
```

## Commands

### Manual Commands
```
/slack-notifications test           ← Send test message to #agency-dashboard
/slack-notifications status         ← Show notification settings
/slack-notifications mute [client]  ← Mute notifications for a client
/slack-notifications unmute [client] ← Unmute
```

### Integration Points
This skill is called automatically by:
- `geo-onboarding` → sends to #new-clients
- `market-onboarding` → sends to #new-clients
- `implementation-orchestrator --update` → sends to #sprint-updates
- `geo-report-pdf` / `market report-pdf` → sends to #deliverables + uploads PDF
- `client-manager --alerts` → sends to #client-alerts
- `flowaccount-billing` → sends to #billing
- Daily cron → sends to #agency-dashboard + #team-standup
