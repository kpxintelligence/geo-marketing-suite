# คู่มือการใช้งาน GEO + Marketing Agency Suite
## ฉบับสมบูรณ์ — เวอร์ชัน April 2026

---

## ภาพรวมระบบ

```
ลูกค้าใหม่ → Onboarding → Audit → Implementation → Report (PDF) → Billing (FlowAccount) → Monitor
                ↑                                                                              ↓
                └──────────────────── Monthly Cycle ────────────────────────────────────────┘
```

ระบบประกอบด้วย **42 skills** แบ่งเป็น 3 กลุ่ม:
- **GEO Skills (18)** — ปรับแต่งเว็บให้ AI search เห็น (ChatGPT, Perplexity, Gemini, Google AIO)
- **Marketing Skills (17)** — วิเคราะห์และสร้าง content การตลาดครบวงจร
- **Agency Ops (7)** — จัดการลูกค้า, บิล, แจ้งเตือน Slack/Discord

---

## ขั้นตอนที่ 1: ติดตั้งระบบ (ครั้งแรกครั้งเดียว)

### 1.1 ติดตั้ง Skills

```bash
# Clone repo ลง skills folder
git clone git@github.com:ballbadboy/geo-marketing-suite.git ~/.claude/skills-repo
cp -R ~/.claude/skills-repo/* ~/.claude/skills/

# ติดตั้ง Python dependencies
pip install reportlab requests beautifulsoup4 lxml
```

### 1.2 ตั้งค่า API Keys

สร้างไฟล์ `.env` ใน skills folder:

```bash
cat >> ~/.claude/skills/.env << 'EOF'
# FlowAccount (Thai Accounting)
FLOWACCOUNT_API_KEY=your-api-key-here
FLOWACCOUNT_COMPANY_ID=your-company-id

# Slack
SLACK_BOT_TOKEN=xoxb-your-slack-bot-token

# Discord
DISCORD_WEBHOOK_GENERAL=https://discord.com/api/webhooks/...
DISCORD_WEBHOOK_BILLING=https://discord.com/api/webhooks/...
DISCORD_WEBHOOK_ALERTS=https://discord.com/api/webhooks/...
EOF
```

#### วิธีหา FlowAccount API Key:
1. Login FlowAccount → **Settings** → **API**
2. คลิก **Generate API Key**
3. Copy API Key + Company ID มาใส่ .env

### 1.3 Setup FlowAccount Products (ครั้งแรก)

เข้าไปที่ FlowAccount → **Products** → สร้าง products เหล่านี้:

| Product Code | ชื่อบริการ | ราคา |
|---|---|---|
| `GEO-AUDIT` | GEO Audit & Analysis | ฿15,000 |
| `GEO-MONTHLY` | GEO Monthly Retainer | ฿25,000/เดือน |
| `GEO-REPORT` | GEO Performance Report | ฿5,000 |
| `MKT-AUDIT` | Marketing Audit & Analysis | ฿15,000 |
| `MKT-MONTHLY` | Marketing Monthly Retainer | ฿30,000/เดือน |
| `MKT-REPORT` | Marketing Performance Report | ฿5,000 |
| `SCHEMA-IMPL` | Schema Implementation | ฿8,000 |
| `CONTENT-PKG` | Content Package (5 pages) | ฿12,000 |
| `SEO-TECH` | Technical SEO Fix Package | ฿10,000 |
| `FULL-SUITE` | GEO + Marketing Full Suite | ฿45,000/เดือน |
| `SETUP-FEE` | One-time Setup Fee | ฿20,000 |
| `CONSULTATION` | Strategy Consultation (1hr) | ฿3,000 |

### 1.4 ตรวจสอบ Integrations

```
/agency-automations --setup
```

ระบบจะแสดง:
```
✅ Slack Bot Token      — Connected
✅ Discord Webhooks     — 8 webhooks configured
✅ FlowAccount API      — Connected (Pro plan)
```

---

## ขั้นตอนที่ 2: เริ่มต้นกับลูกค้าใหม่

### 2.1 เพิ่ม Prospect ลง Pipeline ก่อน

```
/client-manager --pipeline
```

บันทึก prospect ใหม่ โดยระบุ:
- ชื่อธุรกิจ
- ประเภทบริการที่สนใจ (GEO / Marketing / ทั้งคู่)
- มูลค่าโปรเจกต์โดยประมาณ

### 2.2 Quick Snapshot ก่อน Sales Call

ใช้ `/geo quick` หรือ `/market quick` เพื่อดูภาพรวมเร็วก่อนนัดคุย:

```
/geo quick https://example-clinic.com
```

ผลที่ได้ (ภายใน 60 วินาที):
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  GEO QUICK SNAPSHOT — example-clinic.com
  Score: 3/8 (38%) 🔴 Critical
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ❌ Schema Markup    — ไม่มี structured data
  ❌ AI Crawlers      — GPTBot ถูก block
  ❌ llms.txt         — ไม่พบ
  ✅ Meta Tags        — ครบ
  ✅ HTTPS            — Valid SSL
  ❌ Mobile Viewport  — ไม่มี viewport tag
  ✅ Content Structure — H1 OK
  ❌ Page Size        — 4.2MB (ใหญ่เกิน)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Top 3 Quick Wins:
  1. Unblock AI crawlers ใน robots.txt
  2. เพิ่ม llms.txt
  3. เพิ่ม Schema Markup (LocalBusiness)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

> **Tip:** ใช้ผลนี้ใน sales call เพื่อแสดงให้ลูกค้าเห็นปัญหาจริง

---

## ขั้นตอนที่ 3: Onboarding ลูกค้าใหม่

> **กฎ:** ต้องทำ Onboarding ก่อนเสมอ — ห้าม audit ก่อน onboarding

### 3.1 GEO Onboarding

```
/geo-onboarding
```

ระบบจะถามข้อมูลเป็นบล็อค (ไม่ถามทั้งหมดพร้อมกัน):

**Block 1 — ข้อมูลพื้นฐาน:**
- ชื่อธุรกิจ (ไทย + อังกฤษ)
- URL เว็บไซต์
- ที่ตั้ง (เมือง/ย่าน)

**Block 2 — ประเภทธุรกิจ:**
- เลือกประเภท: Medical / Pet Hotel / Restaurant / Senior Living / อื่นๆ
- บริการหลัก 3-5 รายการ
- กลุ่มลูกค้า (คนไทย / Expat / Medical tourist)

**Block 3 — ความน่าเชื่อถือ:**
- ใบรับรอง/รางวัล (JCI, ISO, Michelin ฯลฯ)
- บุคลากรสำคัญ (แพทย์ผู้เชี่ยวชาญ, เชฟรางวัล)
- Rating และจำนวน review

**Block 4 — Digital Presence:**
- Google Business Profile มีหรือไม่?
- Social media channels
- Press mentions / Media coverage

**Block 5 — Technical Access:**
- เพิ่ม code ลงเว็บได้ไหม? (สำหรับ Schema)
- Platform เว็บ (WordPress / Wix / Custom)
- SEO เดิมที่ทำอยู่

**ผลลัพธ์ที่ได้:**
```
clients/abc-clinic/
├── profile.md           ← ข้อมูลลูกค้าครบ
├── baseline-audit.md    ← GEO baseline score
└── quick-wins.md        ← 5 actions ทำได้ทันที
```

**FlowAccount Integration (Auto):**
เมื่อ onboarding เสร็จ ระบบสร้าง client contact ใน FlowAccount อัตโนมัติ — พร้อมสร้าง Setup Fee invoice ให้เลือก

### 3.2 Marketing Onboarding (ถ้ารวม Marketing ด้วย)

```
/market-onboarding
```

ทำแบบเดียวกัน — ข้อมูลที่กรอกแล้วจาก GEO onboarding จะถูก reuse ไม่ต้องกรอกซ้ำ

### 3.3 สร้าง Engagement Record

```
/client-manager --new-engagement abc-clinic
```

ใส่:
- ประเภทสัญญา (Retainer / Project / Performance)
- ค่าบริการรายเดือน
- Setup fee
- เงื่อนไขชำระ (Net 15 / Net 30)
- บริการที่รวมอยู่

---

## ขั้นตอนที่ 4: Audit วิเคราะห์เว็บ

### 4.1 Full GEO Audit

```
/geo audit https://abc-clinic.com
```

ระบบ launch **5 subagents พร้อมกัน**:

| Subagent | วิเคราะห์อะไร |
|---|---|
| geo-ai-visibility | GEO citability, AI crawler access, llms.txt, brand mentions |
| geo-platform-analysis | ความพร้อมสำหรับ ChatGPT / Perplexity / Google AIO |
| geo-technical | Technical SEO, Core Web Vitals, crawlability |
| geo-content | Content quality, E-E-A-T, readability |
| geo-schema | Schema markup, JSON-LD, rich results |

**GEO Score (0-100) คำนวณจาก:**
| หมวด | น้ำหนัก |
|---|---|
| AI Citability & Visibility | 25% |
| Brand Authority Signals | 20% |
| Content Quality & E-E-A-T | 20% |
| Technical Foundations | 15% |
| Structured Data | 10% |
| Platform Optimization | 10% |

**Output:** `GEO-AUDIT-REPORT.md`

### 4.2 Full Marketing Audit

```
/market audit https://abc-clinic.com
```

Launch **5 subagents พร้อมกัน**:
- market-content: คุณภาพ copy, messaging
- market-conversion: CRO, funnel, CTAs
- market-competitive: competitive positioning
- market-technical: Technical SEO, page speed
- market-strategy: กลยุทธ์, pricing, growth

**Output:** `MARKETING-AUDIT.md`

### 4.3 Audit แบบเจาะจง

```bash
# ตรวจ AI Crawler access อย่างเดียว
/geo crawlers https://abc-clinic.com

# ตรวจ Schema markup อย่างเดียว
/geo schema https://abc-clinic.com

# สร้าง llms.txt
/geo llmstxt https://abc-clinic.com

# วิเคราะห์ Brand mentions
/geo brands https://abc-clinic.com

# วิเคราะห์ Landing page conversion
/market landing https://abc-clinic.com/services

# วิเคราะห์ Competitors
/market competitors https://abc-clinic.com
```

---

## ขั้นตอนที่ 5: วางแผน Implementation

```
/implementation-orchestrator abc-clinic
```

ระบบอ่านผล audit แล้วสร้าง sprint plan:

```markdown
# Implementation Plan — ABC Clinic

## Sprint 0 (Quick Wins — Week 1-2)
☐ Unblock AI crawlers in robots.txt (30 min)
☐ Add llms.txt to site root (1 hr)
☐ Fix missing meta descriptions (2 hr)
☐ Add LocalBusiness schema (3 hr)
☐ Compress images — reduce from 4.2MB → <1MB (2 hr)

## Sprint 1 (Core GEO — Week 3-6)
☐ Rewrite homepage with AI-citability focus
☐ Add FAQ schema with medical expertise signals
☐ Create dedicated service pages (bilingual TH+EN)
☐ Build authoritative backlinks on medical directories

## Sprint 2 (Authority Building — Month 2)
☐ Publish 4 expert articles (dr. byline)
☐ Google Business Profile optimization
☐ Video testimonials with schema markup
```

---

## ขั้นตอนที่ 6: สร้าง Content

### 6.1 GEO-Optimized Content

```
/geo-content-writer abc-clinic
```

ระบบใช้ knowledge base ที่เหมาะกับ domain (Medical, Hotel, Real Estate ฯลฯ) เพื่อสร้าง content ที่ AI search จะอ้างอิง

### 6.2 Marketing Content

```bash
# Email sequence
/market emails abc-clinic

# Social media calendar
/market social abc-clinic

# Ad copy
/market ads https://abc-clinic.com

# Copywriting improvements
/market copy https://abc-clinic.com
```

---

## ขั้นตอนที่ 7: สร้าง Report PDF

### 7.1 GEO Report PDF

```
/geo report-pdf https://abc-clinic.com
```

สร้าง `GEO-REPORT.pdf` ที่มี:
- Cover page + GEO Score gauge (0-100)
- Score breakdown ด้วย bar charts
- AI Platform Readiness dashboard
- Crawler Access status table (สี Allow/Block)
- Key Findings แบ่งตาม severity
- Prioritized Action Plan
- Methodology appendix

> **หมายเหตุ:** font ภาษาไทยใช้ Sathu (body) + Krungthep (headings) — ไม่ใช้ Thonburi (ตัวอักษรแตก)

### 7.2 Marketing Report PDF

```
/market report-pdf https://abc-clinic.com
```

สร้าง `MARKETING-REPORT.pdf`

---

## ขั้นตอนที่ 8: Billing ผ่าน FlowAccount

### 8.1 สร้าง Invoice

```
/flowaccount-billing --invoice abc-clinic
```

ระบบจะถาม:
1. เลือกรายการบริการ (พิมพ์เลข คั่นด้วย `,`)
2. เงื่อนไขชำระ (15/30/45/60 วัน)
3. หมายเหตุ (optional)

ตัวอย่าง:
```
→ เลือก: 1, 3, 9    (GEO Audit + MKT Audit + Setup Fee)
→ กำหนดชำระ: 3     (30 วัน)
→ หมายเหตุ: Initial audit package

📄 Invoice Preview:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Client: ABC Clinic
Invoice #: INV-2026-0042

Items:
  GEO Audit & Analysis          ฿15,000
  Marketing Audit & Analysis    ฿15,000
  One-time Setup Fee            ฿20,000
  ─────────────────────────────
  Subtotal:                     ฿50,000
  VAT 7%:                       ฿3,500
  Total:                        ฿53,500

Due Date: 2026-05-09 (30 days)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ยืนยัน? (y/n)
```

เมื่อยืนยัน ระบบ:
- สร้าง invoice ใน FlowAccount อัตโนมัติ
- บันทึกไว้ใน `clients/abc-clinic/billing/invoices.json`
- แจ้ง Slack `#billing` และ Discord `#billing`

### 8.2 Auto-Invoice Triggers

ระบบสร้าง invoice อัตโนมัติเมื่อ:

| Event | Invoice ที่สร้าง |
|---|---|
| Onboarding เสร็จ | Setup Fee (฿20,000) |
| Audit report ส่งแล้ว | GEO/MKT Audit package |
| วันที่ 1 ของเดือน (retainer active) | Monthly Retainer |

### 8.3 ดูสถานะการชำระ

```
/flowaccount-billing --status
```

```
💰 Billing Status — April 2026
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Paid This Month:
  INV-2026-0040  Beauty Clinic   ฿53,500   Paid 2026-04-03

⏳ Pending:
  INV-2026-0042  ABC Clinic      ฿53,500   Due 2026-05-09

🔴 Overdue:
  INV-2026-0038  XYZ Hotel       ฿25,000   Due 2026-03-20 (20 days late)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Collected:  ฿53,500
  Pending:    ฿53,500
  Overdue:    ฿25,000
```

### 8.4 Invoice Reminder อัตโนมัติ

| เวลา | Action |
|---|---|
| 3 วันก่อน due | แจ้งเตือน Slack `#billing` |
| วันครบกำหนด | Final reminder |
| 3 วันหลัง due | Alert `#client-alerts` + flag 🟡 |
| 7 วันหลัง due | Escalate 🔴 + daily reminder |

### 8.5 ดู Revenue Report

```
/flowaccount-billing --report
```

แสดง revenue by service type, collection rate, client breakdown, YTD growth

---

## ขั้นตอนที่ 9: Monitoring รายเดือน

### 9.1 Dashboard ภาพรวม Portfolio

```
/client-manager
```

หรือ

```
/client-manager --dashboard
```

แสดงลูกค้าทั้งหมดพร้อม health score:
- 🟢 Healthy: ทุกอย่างปกติ
- 🟡 Warning: มีบางส่วนต้องดูแล
- 🔴 Critical: ต้องดำเนินการด่วน

**Health scoring คำนวณจาก:**
| Signal | 🟢 | 🟡 | 🔴 |
|---|---|---|---|
| วันที่ส่ง deliverable ล่าสุด | <14 วัน | 14-28 วัน | >28 วัน |
| วันที่ติดต่อล่าสุด | <10 วัน | 10-21 วัน | >21 วัน |
| Implementation progress | On track | 1 wk behind | 2+ wk behind |
| Invoice status | ชำระแล้ว | Pending >7วัน | Overdue >30วัน |
| GEO Score trend | ดีขึ้น | คงที่ | แย่ลง |

### 9.2 ตรวจ At-Risk Clients

```
/client-manager --alerts
```

### 9.3 GEO Citation Monitoring

```
/geo-monitor abc-clinic
```

ตรวจว่าเว็บถูก AI search อ้างอิงหรือไม่ (Perplexity, ChatGPT, Gemini)

### 9.4 Monthly Agency Report

```
/client-manager --agency-report
```

สรุปภาพรวม agency: MRR, delivery performance, client score improvements, wins/challenges

---

## ขั้นตอนที่ 10: ต่อยอดและ Renewal

### 10.1 เพิ่ม Communication Log

```
/client-manager --log abc-clinic
```

บันทึก: วันที่ / ประเภท (Email/Call/Meeting) / สรุป

### 10.2 Proposal ลูกค้าใหม่

```
/market proposal abc-clinic
```

สร้าง `CLIENT-PROPOSAL.md` พร้อม pricing, deliverables, timeline

### 10.3 Skill Evolution (เรียนรู้จากทุก Engagement)

```
/skill-evolution --retro
```

บันทึกสิ่งที่เรียนรู้จาก engagement นี้ลง `_evolution/` — ทำให้ทุก engagement ถัดไปดีขึ้น

---

## Workflow ลูกค้า GEO + Marketing (ครบวงจร)

```
วันที่ 1:   /client-manager --pipeline          ← บันทึก prospect
วันที่ 1:   /geo quick https://...              ← ดูภาพรวมก่อน sales call
วันที่ 3:   /geo-onboarding                     ← เก็บข้อมูลลูกค้า
วันที่ 3:   /market-onboarding                  ← (ถ้ารวม marketing)
วันที่ 3:   /client-manager --new-engagement    ← สร้างสัญญา
วันที่ 3:   /flowaccount-billing --invoice       ← สร้าง Setup Fee invoice
วันที่ 4:   /geo audit https://...              ← Full GEO audit
วันที่ 4:   /market audit https://...           ← Full Marketing audit
วันที่ 5:   /implementation-orchestrator        ← วางแผน sprint
วันที่ 7:   /geo report-pdf + /market report-pdf ← ส่งรายงาน PDF ให้ลูกค้า
วันที่ 7:   /flowaccount-billing --invoice       ← สร้าง Audit invoice
สัปดาห์ 2: /geo schema, /geo-content-writer      ← ทำ Quick Wins
สัปดาห์ 3: /market copy, /market landing         ← ปรับ marketing
เดือนที่ 1: /geo-monitor                         ← ตรวจ AI citations
เดือนที่ 1: /geo report-pdf                      ← Monthly report
เดือนที่ 1: /flowaccount-billing --invoice        ← Retainer invoice (ทุกเดือน)
ทุกเดือน:  /client-manager --agency-report       ← Portfolio overview
ทุก Q:     /skill-evolution --retro              ← เรียนรู้และปรับปรุง
```

---

## Commands อ้างอิงด่วน

### GEO Skills
```bash
/geo quick <url>              # 60-sec snapshot
/geo audit <url>              # Full audit (5 subagents)
/geo crawlers <url>           # ตรวจ AI bot access
/geo schema <url>             # ตรวจ/สร้าง Schema
/geo llmstxt <url>            # สร้าง llms.txt
/geo brands <url>             # Brand mentions
/geo platforms <url>          # Platform-specific (ChatGPT/Perplexity/Gemini)
/geo content <url>            # Content + E-E-A-T
/geo technical <url>          # Technical SEO
/geo citability <url>         # AI citation readiness score
/geo report <url>             # Markdown report
/geo report-pdf <url>         # PDF report พร้อมกราฟ
/geo-content-writer <client>  # สร้าง GEO-optimized content
/geo-monitor <client>         # ติดตาม AI citations
/geo-multilang <client>       # Thai+English bilingual content
```

### Marketing Skills
```bash
/market quick <url>           # 60-sec marketing snapshot
/market audit <url>           # Full audit (5 subagents)
/market copy <url>            # Copy improvements
/market emails <topic>        # Email sequences
/market social <topic>        # Social media calendar
/market ads <url>             # Ad creative + copy
/market funnel <url>          # Funnel analysis
/market competitors <url>     # Competitive intelligence
/market landing <url>         # Landing page CRO
/market launch <product>      # Launch playbook
/market proposal <client>     # Client proposal
/market brand <url>           # Brand voice guidelines
/market seo <url>             # SEO content audit
/market report <url>          # Markdown report
/market report-pdf <url>      # PDF report
```

### Agency Operations
```bash
/client-manager               # Dashboard ทุก client
/client-manager --client abc  # Detail client เดี่ยว
/client-manager --pipeline    # Sales pipeline
/client-manager --alerts      # At-risk clients
/client-manager --log abc     # บันทึก communication
/client-manager --agency-report # Monthly agency summary

/flowaccount-billing          # Billing dashboard
/flowaccount-billing --invoice abc  # สร้าง invoice
/flowaccount-billing --status       # สถานะชำระเงิน
/flowaccount-billing --overdue      # Invoice เกินกำหนด
/flowaccount-billing --report       # Revenue report

/implementation-orchestrator abc    # Sprint plan จาก audit
/agency-automations --setup         # ตั้งค่า integrations
/agency-automations --status        # ตรวจสอบ automations
/skill-evolution --retro            # Quarterly learning review
/knowledge-updater                  # อัปเดต domain knowledge
```

---

## FlowAccount Integration สรุป

### เชื่อมต่ออย่างไร?

```
Onboarding  →  สร้าง Contact ใน FlowAccount อัตโนมัติ
Audit done  →  แนะนำสร้าง Audit Invoice
เดือนละครั้ง →  สร้าง Retainer Invoice อัตโนมัติ
Invoice late →  แจ้ง Slack + Discord + flag client health
```

### ไฟล์ที่เก็บข้อมูล Billing ของลูกค้า

```
clients/abc-clinic/
└── billing/
    ├── invoices.json          ← ประวัติ invoices ทั้งหมด
    ├── payment-history.json   ← ประวัติการชำระ
    └── billing-config.json    ← การตั้งค่า billing ลูกค้า
```

### API Endpoints ที่ใช้

| Endpoint | วัตถุประสงค์ |
|---|---|
| `POST /contacts` | สร้าง/อัปเดต client contact |
| `POST /billing-notes` | สร้าง invoice |
| `GET /billing-notes` | ดู invoice ทั้งหมด |
| `PUT /billing-notes/{id}/status` | อัปเดตสถานะชำระ |
| `GET /products` | ดูรายการ products |

---

## ข้อควรจำ (Critical Rules)

1. **Onboarding ก่อนเสมอ** — ห้าม audit ก่อน onboarding
2. **Thai fonts:** ใช้ Sathu + Krungthep เท่านั้น (Thonburi/Ayuthaya ตัวแตก)
3. **Thai font size:** ใหญ่กว่า English +3-4pt ที่ visual size เดียวกัน
4. **PDF:** A4 สำหรับลูกค้าไทย
5. **Report:** frame findings เป็น "โอกาส" ไม่ใช่ "ความล้มเหลว"
6. **ห้ามแต่ง data:** ข้อมูลไม่ครบ ดีกว่าข้อมูลที่แต่งขึ้น

---

*คู่มือนี้ครอบคลุม GEO + Marketing Agency Suite v1.0 (Q1 2026)*
*อัปเดตล่าสุด: 2026-04-09*
