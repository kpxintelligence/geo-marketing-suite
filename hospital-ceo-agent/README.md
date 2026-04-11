# Hospital CEO Agent 🏥

**AI-powered Hospital Management System for Thai Private Hospitals**

ระบบ AI บริหารโรงพยาบาลเอกชนไทย — ใช้ Multi-Agent Architecture โดยมี CEO Agent เป็น Orchestrator มอบหมายงานให้ Sub-Agent 10 ตัว ครอบคลุมทุกด้านของการบริหาร รพ.

## Features

- **Multi-Agent Architecture** — CEO Agent + 10 specialized Sub-Agents
- **JCI Accreditation Support** — ครบทั้ง 14 chapters + IPSG 6 goals + gap analysis
- **HA Thailand Compatibility** — JCI ↔ HA mapping สำหรับ dual accreditation
- **Social Security Integration** — รองรับ 3 revenue streams (Self-pay, Insurance, ประกันสังคม)
- **Bilingual** — Thai + English (ภาษาไทยหลัก + ศัพท์เฉพาะภาษาอังกฤษ)
- **Templates & Workflows** — Board report, JCI readiness, crisis management
- **Knowledge Learning System** — คลังความรู้ที่เรียนรู้จากการใช้งาน ยิ่งใช้ยิ่งฉลาด
- **Self-Upgrade System** — Agent วิวัฒนาการตัวเองจาก lessons learned + user feedback
- **CEO Knowledge Base** — คลังความรู้ระดับ MBA/MHA ครบ 14 domains (~170KB, 300+ หน้า)
- **Complete Documentation** — คู่มือ Install/Uninstall/Usage ละเอียดทุกขั้นตอน

## Architecture

```
                    ┌──────────────┐
                    │  CEO Agent   │
                    │ Orchestrator │
                    └──────┬───────┘
                           │
    ┌──────┬──────┬──────┬─┴──┬──────┬──────┬──────┬──────┬──────┐
    │      │      │      │    │      │      │      │      │      │
  ┌─▼─┐ ┌─▼─┐ ┌─▼─┐ ┌─▼─┐ ┌▼──┐ ┌─▼─┐ ┌─▼─┐ ┌─▼─┐ ┌─▼─┐ ┌─▼─┐
  │CFO│ │COO│ │CMO│ │CHRO│ │CIO│ │CNO│ │STR│ │CMP│ │JCI│ │PX │
  └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘ └───┘
```

## Sub-Agents

| Agent | Role | Scope |
|-------|------|-------|
| **CFO** | Chief Financial Officer | งบประมาณ, รายได้, ต้นทุน, DRG, ประกันสังคม |
| **COO** | Chief Operating Officer | Patient flow, beds, OR, supply chain, facility |
| **CMO** | Chief Medical Officer | Clinical quality, pathways, credentialing |
| **CHRO** | Chief HR Officer | Workforce, recruitment, retention, training |
| **CIO** | Chief Information Officer | HIS/EMR, digital, cybersecurity, PDPA |
| **CNO** | Chief Nursing Officer | Nursing ops, IPSG, infection control, safety |
| **Strategy** | Business Development | Market analysis, growth, partnerships |
| **Compliance** | Regulatory | HA Thailand, กฎหมาย, ประกันสังคม, PDPA |
| **JCI** | JCI Accreditation | 14 chapters, gap analysis, mock survey |
| **PX** | Patient Experience | Satisfaction, journey mapping, complaints |

## Folder Structure

```
hospital-ceo-agent/
├── SKILL.md                     # CEO Orchestrator (main entry)
├── .gitignore                   # Protects hospital-specific knowledge
│
├── agents/                      # 10 Sub-Agent definitions
│   ├── cfo-agent.md             #   Chief Financial Officer
│   ├── coo-agent.md             #   Chief Operating Officer
│   ├── cmo-agent.md             #   Chief Medical Officer
│   ├── chro-agent.md            #   Chief HR Officer
│   ├── cio-agent.md             #   Chief Information Officer
│   ├── cno-agent.md             #   Chief Nursing Officer
│   ├── strategy-agent.md        #   Strategy & Business Dev
│   ├── compliance-agent.md      #   Regulatory Compliance
│   ├── jci-agent.md             #   JCI Accreditation
│   └── px-agent.md              #   Patient Experience
│
├── jci/                         # JCI Knowledge Base (14 chapters)
│   ├── overview.md              #   JCI 7th Edition overview
│   ├── ipsg.md                  #   International Patient Safety Goals
│   ├── acc.md ~ moi.md          #   All 14 chapter files
│   ├── gap-analysis-template.md #   Gap assessment template
│   └── jci-vs-ha-mapping.md     #   JCI ↔ HA Thailand mapping
│
├── knowledge/                   # ★ Intelligent Knowledge System
│   ├── README.md                #   Knowledge system documentation
│   ├── hospital-profile.md      #   Hospital-specific data (auto-generated, not in repo)
│   ├── lessons-learned.md       #   Lessons from every engagement (auto-generated, not in repo)
│   ├── patterns.md              #   Proven problem-solution patterns
│   ├── agent-performance.md     #   Agent performance tracking
│   ├── decisions-log.md         #   Strategic decision archive (auto-generated, not in repo)
│   └── upgrade-log.md           #   Self-upgrade history
│
├── docs/                        # ★ Complete Documentation
│   ├── INSTALL.md               #   Install/Uninstall/Update guide
│   └── USAGE.md                 #   Full command & usage reference
│
├── references/                  # ★ CEO Knowledge Base (MBA/MHA Level)
│   ├── ceo-competency-framework.md    #   Master Index — 14 domains, FACHE blueprint
│   ├── hospital-financial-management.md #  การเงิน รพ. 9 หัวข้อ (~47KB)
│   ├── hospital-operations-strategy-governance.md # ปฏิบัติการ+กลยุทธ์ 19 หัวข้อ (~59KB)
│   ├── healthcare-hr-leadership.md    #   HR + Leadership 18 หัวข้อ (~53KB)
│   ├── hospital-kpi-guide.md          #   คู่มือ KPI
│   └── thai-healthcare-law.md         #   กฎหมาย รพ.ไทย
│
├── templates/                   # Report templates
│   ├── board-report.md
│   └── jci-readiness-report.md
│
├── workflows/                   # Standard workflows
│   ├── jci-preparation.md       #   24-month JCI preparation
│   ├── monthly-review.md        #   Monthly executive review
│   └── crisis-management.md     #   Crisis response framework
│
└── README.md
```

## Quick Start / เริ่มต้นใช้งาน

```bash
# 1. Clone
git clone https://github.com/ballbadboy/hospital-ceo-agent.git

# 2. Copy to Claude Code skills
cp -r hospital-ceo-agent ~/.claude/skills/

# 3. Start Claude Code
claude

# 4. ใช้คำสั่งเดียว:
> /ceo                              # เมนูหลัก
> /ceo พยาบาลลาออกเยอะ ทำยังไง        # พิมพ์อะไรก็ได้
> /ceo jci                          # ทางลัด JCI status
```

For detailed instructions, see **[docs/INSTALL.md](docs/INSTALL.md)**

## `/ceo` Command System — คำสั่งเดียวทำได้ทุกอย่าง

**ไม่ต้องจำ 60 คำสั่ง — ใช้ `/ceo` แล้วตามด้วยอะไรก็ได้:**

| วิธีใช้ | ตัวอย่าง | ผลลัพธ์ |
|---------|---------|---------|
| **เมนู** | `/ceo` | แสดง Dashboard 10 หมวดให้เลือก |
| **พิมพ์เลย** | `/ceo ต้นทุนสูง ทำไง` | CEO เข้าใจเอง → delegate ให้ agent ที่ใช่ |
| **ทางลัด** | `/ceo board` | สร้าง Board report ทันที |

### Shortcuts ทางลัด

| Shortcut | ทำอะไร |
|----------|--------|
| `/ceo board` | Board report ประจำเดือน |
| `/ceo jci` | JCI readiness + top gaps |
| `/ceo finance` | สรุปการเงิน |
| `/ceo kpi` | KPI dashboard ทุกมิติ |
| `/ceo quality` | Clinical quality + safety |
| `/ceo hr` | Staffing & turnover |
| `/ceo px` | Patient experience |
| `/ceo crisis [เรื่อง]` | Crisis Mode |
| `/ceo plan [เรื่อง]` | วางแผนกลยุทธ์ |
| `/ceo learn [ข้อมูล]` | บันทึกความรู้ |
| `/ceo upgrade` | ปรับปรุง agent |
| `/ceo help` | ดูคำสั่งทั้งหมด |
| `/ceo status` | สถานะ knowledge |

## Documentation

- **[Install/Uninstall Guide](docs/INSTALL.md)** — ขั้นตอนละเอียดทั้งติดตั้ง อัพเดท ถอดถอน แก้ปัญหา
- **[Usage Guide](docs/USAGE.md)** — คู่มือ `/ceo` command ครบถ้วน + ตัวอย่างการใช้งาน
- **[Knowledge System](knowledge/README.md)** — ระบบคลังความรู้ที่เรียนรู้ได้

## Knowledge Learning System

```
┌─────────┐     ┌──────────┐     ┌─────────┐     ┌─────────┐
│  WORK   │────▶│ REFLECT  │────▶│ CAPTURE │────▶│  APPLY  │──┐
│ ทำงาน    │     │ ทบทวน     │     │ บันทึก   │     │ นำไปใช้  │  │
└─────────┘     └──────────┘     └─────────┘     └─────────┘  │
     ▲                                                         │
     └─────────────────────────────────────────────────────────┘
                        Continuous Learning Loop
```

- **Auto-capture** — บันทึก lessons learned อัตโนมัติหลังทุก engagement
- **Pattern library** — รูปแบบปัญหา+วิธีแก้ที่พิสูจน์แล้ว (pre-loaded 5 patterns)
- **Self-upgrade** — Agent ปรับปรุงตัวเองจาก feedback + lessons
- **Hospital memory** — จำข้อมูลเฉพาะ รพ.ของคุณ ไม่ต้องบอกซ้ำ

## Use Cases

| Scenario | Agents Involved |
|----------|----------------|
| "ต้นทุนต่อเตียงสูงเกินไป" | CFO + COO + CHRO |
| "เตรียมรับ JCI accreditation" | JCI + all agents |
| "อยากเปิดศูนย์มะเร็งใหม่" | Strategy + CFO + CMO + CHRO |
| "พยาบาลลาออกเยอะมาก" | CHRO + CNO + CFO |
| "Patient NPS ต่ำลง" | PX + CNO + COO |
| "เตรียม Board meeting เดือนนี้" | CEO + all agents |
| "เกิด sentinel event" | CMO + CNO + JCI + Compliance |

## Target Hospital Profile

- **Type:** Private hospital in Thailand
- **Size:** 50-500 beds
- **Revenue:** Self-pay + Private Insurance + Social Security
- **Standards:** HA Thailand (existing) + JCI (target)
- **Compliance:** Thai healthcare laws, PDPA

## License

MIT License — Free to use, modify, and distribute.

## Contributing

Contributions welcome! Areas that need expansion:
- Financial model templates
- DRG/RW reference data
- Additional workflow scenarios
- Thai regulatory updates
- JCI 8th Edition updates (when available)

## Changelog

### v3.0 (2026-03-10)
- **CEO Knowledge Base** — คลังความรู้ระดับ MBA/MHA ครบ 14 domains (~170KB)
  - CEO Competency Framework (IHF + ACHE + NCHL + WHO)
  - Hospital Financial Management (9 หัวข้อ)
  - Operations, Strategy & Governance (19 หัวข้อ)
  - Healthcare HR & Leadership (18 หัวข้อ)
- SKILL.md updated — Agent อ่านคลังความรู้ MBA/MHA ก่อนตอบ

### v2.1 (2026-03-10)
- **`/ceo` Command System** — คำสั่งเดียวทำได้ทุกอย่าง (Dashboard + Smart Routing + Shortcuts)
- Simplified USAGE.md — จาก 60+ คำสั่ง เหลือ `/ceo` คำสั่งเดียว
- Updated README.md — Quick Start ใช้ `/ceo`

### v2.0 (2026-03-10)
- Added Knowledge Learning System (6 knowledge files)
- Added Self-Upgrade System
- Added INSTALL.md (detailed install/uninstall/update guide)
- Added USAGE.md (complete command reference with examples)
- Added .gitignore to protect hospital-specific data
- Pre-loaded 5 proven problem-solution patterns

### v1.0 (2026-03-09)
- Initial release: CEO Agent + 10 Sub-Agents
- JCI 7th Edition Knowledge Base (14 chapters)
- References, Templates, Workflows

---

Built with Claude Code Skills Architecture.
