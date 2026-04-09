# FlowAccount Billing — Invoice & Payment Management

## Description
FlowAccount integration for creating invoices, tracking payments, and managing agency billing. Automatically generates invoices based on client engagements, tracks payment status, and sends reminders for overdue invoices.

## Trigger
- `/flowaccount-billing` — Billing dashboard
- `/flowaccount-billing --invoice [slug]` — Create invoice for client
- `/flowaccount-billing --status` — Payment status overview
- `/flowaccount-billing --overdue` — List overdue invoices

## Prerequisites

### FlowAccount API Setup
1. Login to FlowAccount → Settings → API
2. Generate API Key (requires Pro/Business plan)
3. Save credentials:
   ```bash
   cat >> ~/.claude/skills/.env << 'EOF'
   FLOWACCOUNT_API_KEY=your-api-key-here
   FLOWACCOUNT_COMPANY_ID=your-company-id
   EOF
   ```

### FlowAccount API Base URL
```
https://openapi.flowaccount.com/v1
```

### Required API Endpoints
| Endpoint | Method | Purpose |
|---|---|---|
| `/contacts` | POST | Create/update client contact |
| `/billing-notes` | POST | Create invoice |
| `/billing-notes/{id}` | GET | Get invoice details |
| `/billing-notes` | GET | List all invoices |
| `/billing-notes/{id}/status` | PUT | Update payment status |
| `/products` | GET/POST | Manage service products |

## Service Products Setup

Create these products in FlowAccount first (one-time setup):

| Product Code | ชื่อบริการ | ราคาเริ่มต้น |
|---|---|---|
| `GEO-AUDIT` | GEO Audit & Analysis | ฿15,000 |
| `GEO-MONTHLY` | GEO Monthly Retainer | ฿25,000/mo |
| `GEO-REPORT` | GEO Performance Report | ฿5,000 |
| `MKT-AUDIT` | Marketing Audit & Analysis | ฿15,000 |
| `MKT-MONTHLY` | Marketing Monthly Retainer | ฿30,000/mo |
| `MKT-REPORT` | Marketing Performance Report | ฿5,000 |
| `SCHEMA-IMPL` | Schema Implementation | ฿8,000 |
| `CONTENT-PKG` | Content Package (5 pages) | ฿12,000 |
| `SEO-TECH` | Technical SEO Fix Package | ฿10,000 |
| `FULL-SUITE` | GEO + Marketing Full Suite | ฿45,000/mo |
| `SETUP-FEE` | One-time Setup Fee | ฿20,000 |
| `CONSULTATION` | Strategy Consultation (1hr) | ฿3,000 |

## Workflow

### 1. Create Client Contact (Auto on Onboarding)
When `/geo-onboarding` or `/market-onboarding` completes:

```python
def create_flowaccount_contact(client_data):
    """Create client contact in FlowAccount."""
    payload = {
        "contactType": 3,  # Customer
        "contactName": client_data["business_name"],
        "contactAddress": client_data.get("address", ""),
        "contactTaxId": client_data.get("tax_id", ""),
        "contactEmail": client_data.get("email", ""),
        "contactPhone": client_data.get("phone", ""),
        "contactNote": f"Domain: {client_data.get('domain', 'Other')}"
    }
    return flowaccount_api("POST", "/contacts", payload)
```

### 2. Create Invoice
**Command:**
```
/flowaccount-billing --invoice abc-clinic
```

**Interactive Flow:**
```
ระบบถาม: สร้าง invoice สำหรับ ABC Clinic
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

เลือกรายการ (พิมพ์ตัวเลข, คั่นด้วย ,):
1. GEO Audit & Analysis — ฿15,000
2. GEO Monthly Retainer — ฿25,000
3. Marketing Audit & Analysis — ฿15,000
4. Marketing Monthly Retainer — ฿30,000
5. Schema Implementation — ฿8,000
6. Content Package (5 pages) — ฿12,000
7. Technical SEO Fix Package — ฿10,000
8. GEO + Marketing Full Suite — ฿45,000
9. One-time Setup Fee — ฿20,000
10. Strategy Consultation — ฿3,000
11. Custom item (ระบุเอง)

→ User: 1, 3, 9

กำหนดชำระ:
1. ทันที (Due on receipt)
2. 15 วัน
3. 30 วัน (Recommended)
4. 45 วัน
5. 60 วัน

→ User: 3

หมายเหตุ (optional):
→ User: Initial audit package — GEO + Marketing

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📄 Invoice Preview:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Client: ABC Clinic
Invoice #: INV-2026-0042

Items:
  1. GEO Audit & Analysis          ฿15,000
  2. Marketing Audit & Analysis     ฿15,000
  3. One-time Setup Fee             ฿20,000
  ─────────────────────────────────
  Subtotal:                         ฿50,000
  VAT 7%:                          ฿3,500
  Total:                           ฿53,500

Due Date: 2026-04-08 (30 days)
Note: Initial audit package — GEO + Marketing

ยืนยันสร้าง invoice? (y/n)
```

### 3. Invoice Creation API
```python
def create_invoice(client_slug, items, due_days=30, note=""):
    """Create invoice in FlowAccount."""
    client_data = load_client_profile(client_slug)
    contact = find_or_create_contact(client_data)

    line_items = []
    for item in items:
        line_items.append({
            "productName": item["name"],
            "quantity": item.get("quantity", 1),
            "unitPrice": item["price"],
            "vatType": 1  # Include VAT
        })

    due_date = (datetime.now() + timedelta(days=due_days)).strftime("%Y-%m-%d")

    payload = {
        "contactId": contact["id"],
        "documentDate": datetime.now().strftime("%Y-%m-%d"),
        "dueDate": due_date,
        "items": line_items,
        "note": note,
        "documentType": 4  # Invoice / ใบแจ้งหนี้
    }

    result = flowaccount_api("POST", "/billing-notes", payload)

    # Save to client folder
    save_invoice_record(client_slug, result)

    # Notify team
    notify_slack("#billing", f"💰 Invoice #{result['documentSerial']} created for {client_data['business_name']} — ฿{result['grandTotal']:,.0f}")
    notify_discord("DISCORD_WEBHOOK_BILLING", f"💰 Invoice created: {client_data['business_name']} — ฿{result['grandTotal']:,.0f}")

    return result
```

### 4. Track Payment Status
```
/flowaccount-billing --status
```

**Output:**
```
💰 Billing Status — March 2026
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Paid This Month:
  INV-2026-0038  Beauty Plus     ฿53,500   Paid 2026-03-05
  INV-2026-0039  XYZ Hotel       ฿25,000   Paid 2026-03-07

⏳ Pending:
  INV-2026-0040  ABC Clinic      ฿50,000   Due 2026-03-15
  INV-2026-0041  DEF Restaurant  ฿30,000   Due 2026-03-20

🔴 Overdue:
  INV-2026-0035  GHI Spa         ฿45,000   Due 2026-02-28 (9 days late)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Summary:
  Collected:    ฿78,500
  Pending:      ฿80,000
  Overdue:      ฿45,000
  Total MRR:    ฿203,500
```

### 5. Overdue Invoice Reminders
```
/flowaccount-billing --overdue
```

Automatically:
- **3 days before due:** Send reminder via Slack #billing
- **On due date:** Send final reminder
- **3 days after due:** Alert #client-alerts + flag client health 🟡
- **7 days after due:** Escalate to 🔴 + daily reminder

### 6. Auto-Invoice on Milestones

**Trigger Conditions:**
| Event | Auto-Action |
|---|---|
| Onboarding complete | Create Setup Fee invoice |
| First audit delivered | Create Audit invoice |
| Monthly retainer due (1st of month) | Create Retainer invoice |
| Ad-hoc deliverable complete | Suggest invoice creation |

```python
def check_auto_invoice_triggers(client_slug):
    """Check if any auto-invoice conditions are met."""
    client = load_client_data(client_slug)
    engagement = client.get("engagement", {})

    triggers = []

    # Check: Onboarding complete but no setup fee invoiced
    if engagement.get("onboarding_complete") and not engagement.get("setup_fee_invoiced"):
        triggers.append({
            "type": "setup_fee",
            "items": [{"name": "One-time Setup Fee", "price": 20000}],
            "reason": "Onboarding completed"
        })

    # Check: Audit delivered but not invoiced
    if engagement.get("audit_delivered") and not engagement.get("audit_invoiced"):
        services = engagement.get("services", [])
        items = []
        if "GEO" in services:
            items.append({"name": "GEO Audit & Analysis", "price": 15000})
        if "Marketing" in services:
            items.append({"name": "Marketing Audit & Analysis", "price": 15000})
        triggers.append({
            "type": "audit",
            "items": items,
            "reason": "Audit report delivered"
        })

    # Check: Monthly retainer due
    if engagement.get("retainer_active"):
        last_invoice = engagement.get("last_retainer_invoice_date")
        if not last_invoice or days_since(last_invoice) >= 28:
            retainer_type = engagement.get("retainer_type", "GEO-MONTHLY")
            retainer_amount = engagement.get("retainer_amount", 25000)
            triggers.append({
                "type": "retainer",
                "items": [{"name": PRODUCT_NAMES[retainer_type], "price": retainer_amount}],
                "reason": "Monthly retainer due"
            })

    return triggers
```

## Invoice Data Storage

Each client folder gets billing data:
```
clients/[slug]/
├── billing/
│   ├── invoices.json          ← All invoice records
│   ├── payment-history.json   ← Payment records
│   └── billing-config.json    ← Client billing preferences
```

**invoices.json format:**
```json
{
  "invoices": [
    {
      "id": "INV-2026-0042",
      "flowaccount_id": "abc123",
      "date": "2026-03-09",
      "due_date": "2026-04-08",
      "items": [
        {"name": "GEO Audit", "amount": 15000},
        {"name": "Setup Fee", "amount": 20000}
      ],
      "subtotal": 35000,
      "vat": 2450,
      "total": 37450,
      "status": "pending",
      "paid_date": null
    }
  ]
}
```

## API Helper

```python
import requests
import os

FLOWACCOUNT_BASE = "https://openapi.flowaccount.com/v1"

def flowaccount_api(method, endpoint, data=None):
    """Make FlowAccount API request."""
    api_key = os.environ.get("FLOWACCOUNT_API_KEY")
    company_id = os.environ.get("FLOWACCOUNT_COMPANY_ID")

    if not api_key:
        raise ValueError("FLOWACCOUNT_API_KEY not set in ~/.claude/skills/.env")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "cid": company_id
    }

    url = f"{FLOWACCOUNT_BASE}{endpoint}"

    if method == "GET":
        response = requests.get(url, headers=headers, params=data)
    elif method == "POST":
        response = requests.post(url, headers=headers, json=data)
    elif method == "PUT":
        response = requests.put(url, headers=headers, json=data)
    else:
        raise ValueError(f"Unsupported method: {method}")

    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        error_detail = response.text[:500] if response.text else "No response body"
        raise RuntimeError(
            f"FlowAccount API error {response.status_code} on {method} {endpoint}: {error_detail}"
        ) from e
    return response.json()
```

## Monthly Revenue Report

```
/flowaccount-billing --report
```

**Output:**
```
💰 Revenue Report — March 2026
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Revenue by Service:
  GEO Monthly Retainer     ฿125,000  (4 clients)
  Marketing Monthly         ฿90,000  (3 clients)
  Audit Packages            ฿45,000  (3 audits)
  One-time Services         ฿28,000  (Schema + Content)
  ─────────────────────────────────
  Total Revenue:           ฿288,000

Collection Rate: 87% (฿250,560 collected)

Client Revenue Breakdown:
  Beauty Plus Clinic        ฿45,000/mo  ✅ Paid
  ABC Clinic               ฿35,000/mo  ⏳ Pending
  XYZ Hotel                ฿55,000/mo  ✅ Paid
  DEF Restaurant           ฿30,000/mo  ⏳ Pending

YTD Revenue: ฿864,000
YTD Growth: +23% vs last quarter
```

## Integration with Client Manager

The billing data integrates with `client-manager`:
- `--dashboard` shows invoice status per client
- `--alerts` flags overdue invoices as 🔴
- `--agency-report` includes revenue summary
- Health scoring uses invoice status as one of 5 dimensions

## Integration with Slack & Discord

All billing events auto-notify:
- Invoice created → #billing
- Payment received → #billing
- Overdue alert → #billing + #client-alerts
- Monthly summary → #agency-dashboard
