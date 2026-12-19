# GEO + Marketing Agency Suite

ชุดเครื่องมือ AI สำหรับรันธุรกิจ Agency ด้าน GEO (Generative Engine Optimization) และ Digital Marketing แบบครบวงจร

สร้างบน **Claude Code / OpenCode skills framework** — ใช้ได้กับ AI agents หลายตัว

---

## สิ่งที่มีในชุด

**รวมทั้งหมด 96 skills:**
- 18 GEO skills (ปรับเว็บให้ AI แนะนำ)
- 17 Marketing skills (การตลาดดิจิทัล)
- 35 SEO + Marketing skills จาก Corey Haines (SEO, CRO, Content, Email, กลยุทธ์)
- 1 Custom Hybrid skill (รวม SEO+GEO)
- 7 Agency Operations (บริหาร agency)
- ฐานความรู้ + คู่มือทีม

---

### GEO Skills (18 skills)
ปรับเว็บไซต์ให้ AI Search แนะนำ (ChatGPT, Perplexity, Gemini, Google AI Overviews)

| Skill | ทำอะไร |
|---|---|
| `geo` | ตัวควบคุมหลัก — ส่งต่อไปยัง skill ย่อย |
| `geo-audit` | ตรวจ GEO+SEO ครบวงจร (รัน subagent คู่ขนาน) |
| `geo-onboarding` | รับลูกค้าใหม่ + ตั้งค่าโปรเจค |
| `geo-citability` | ให้คะแนน AI Citability (0-100) |
| `geo-crawlers` | ตรวจว่า AI crawler เข้าเว็บได้ไหม |
| `geo-llmstxt` | สร้างและตรวจสอบไฟล์ llms.txt |
| `geo-schema` | ตรวจและสร้าง Schema.org สำหรับ AI |
| `geo-technical` | ตรวจ Technical SEO เฉพาะ GEO |
| `geo-content` | ประเมินคุณภาพเนื้อหา E-E-A-T |
| `geo-brand-mentions` | สแกน Brand Mention ทั่วเว็บ |
| `geo-platform-optimizer` | ปรับเฉพาะแพลตฟอร์ม (ChatGPT, Gemini ฯลฯ) |
| `geo-competitor` | วิเคราะห์คู่แข่ง + หา gap |
| `geo-content-writer` | เขียน content ที่ AI ชอบ cite (แยกตามอุตสาหกรรม) |
| `geo-monitor` | ติดตาม AI citation ต่อเนื่อง |
| `geo-multilang` | สร้าง schema + content ทั้งไทยและอังกฤษ |
| `geo-rag` | ฐานความรู้เฉพาะอุตสาหกรรม (Medical, Pet, Dining, Real Estate) |
| `geo-report` | สร้างรายงาน GEO แบบ Markdown |
| `geo-report-pdf` | สร้างรายงาน PDF พร้อมกราฟ + แผนภูมิ |

### Marketing Skills (17 skills)
การตลาดดิจิทัลครบวงจร ตั้งแต่ audit ถึงลงมือทำ

| Skill | ทำอะไร |
|---|---|
| `market` | ตัวควบคุมหลัก — ส่งต่อไปยัง skill ย่อย |
| `market-audit` | ตรวจการตลาดครบวงจร |
| `market-onboarding` | รับลูกค้าใหม่ + ตั้งค่าโปรเจค |
| `market-ads` | สร้างชิ้นงานโฆษณา |
| `market-brand` | วิเคราะห์เสียงแบรนด์ |
| `market-competitors` | วิเคราะห์คู่แข่ง |
| `market-copy` | วิเคราะห์และเขียน copy |
| `market-emails` | สร้างลำดับอีเมล |
| `market-funnel` | วิเคราะห์และปรับ Sales Funnel |
| `market-landing` | วิเคราะห์ Landing Page (CRO) |
| `market-launch` | แผนเปิดตัวสินค้า/บริการ |
| `market-proposal` | สร้าง proposal ให้ลูกค้า |
| `market-report` | สร้างรายงานการตลาด Markdown |
| `market-report-pdf` | สร้างรายงาน PDF สำหรับลูกค้า |
| `market-seo` | ตรวจ SEO ด้านเนื้อหา |
| `market-social` | ปฏิทิน Social Media |

### 🛠 Agency Operations (8 skills)
| Skill | Purpose |
|---|---|
| `client-manager` | Agency CRM and client portfolio management |
| `implementation-orchestrator` | Turn audit findings into sprint-based plans |
| `skill-evolution` | Continuous learning and improvement system |
| `knowledge-updater` | Update domain knowledge base from client engagements |
| `slack-notifications` | Slack integration for team and client notifications |
| `discord-notifications` | Discord integration for internal team coordination |
| `flowaccount-billing` | FlowAccount invoicing and payment tracking |
| `agency-automations` | Workflow automation orchestrator |

### SEO + Marketing Skills จาก Corey Haines (35 skills)
Skills จาก [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) เสริมส่วนที่ suite เดิมยังขาด

#### SEO และการค้นหา (5)
| Skill | ทำอะไร |
|---|---|
| `seo-audit-detailed` | ตรวจ Technical + On-page SEO เชิงลึก |
| `ai-seo` | เชื่อม SEO กับ AI Search (AEO/GEO/LLMO) |
| `programmatic-seo` | สร้างหน้าเว็บจำนวนมากจาก template + data |
| `schema-markup` | ใส่ Structured Data สำหรับ Rich Snippets |
| `site-architecture` | ออกแบบโครงสร้างเว็บ + URL |

#### เนื้อหาและ Copy (5)
| Skill | ทำอะไร |
|---|---|
| `content-strategy` | วางแผน content 3-6 เดือน |
| `copywriting` | เขียน copy ที่ขายได้ |
| `copy-editing` | แก้ไข copy ให้ชัดเจนขึ้น |
| `ad-creative` | สร้างชิ้นงานโฆษณา |
| `social-content` | ปฏิทิน + content สำหรับ Social |

#### อีเมลและ Outreach (3)
| Skill | ทำอะไร |
|---|---|
| `cold-email` | เขียน cold email หาลูกค้าใหม่ |
| `email-sequence` | สร้างลำดับอีเมล nurture |
| `lead-magnets` | ออกแบบของแถมเก็บ email |

#### CRO — เพิ่ม Conversion (7)
| Skill | ทำอะไร |
|---|---|
| `page-cro` | ปรับหน้าเว็บให้ convert |
| `signup-flow-cro` | ปรับ flow การสมัคร |
| `form-cro` | ปรับฟอร์มให้กรอกเสร็จ |
| `popup-cro` | ปรับ popup/modal |
| `onboarding-cro` | ปรับ onboarding หลังสมัคร |
| `paywall-upgrade-cro` | ปรับให้คน upgrade จาก free |
| `ab-test-setup` | ออกแบบ A/B test |

#### กลยุทธ์และวิจัย (13)
| Skill | ทำอะไร |
|---|---|
| `competitor-alternatives` | วิเคราะห์คู่แข่ง + หาจุดต่าง |
| `customer-research` | วิจัยลูกค้าเป้าหมาย |
| `marketing-psychology` | ใช้จิตวิทยาการตลาด |
| `marketing-ideas` | Brainstorm ไอเดียแคมเปญ |
| `pricing-strategy` | วางกลยุทธ์ราคา |
| `launch-strategy` | แผนเปิดตัวสินค้า |
| `referral-program` | ออกแบบโปรแกรมแนะนำเพื่อน |
| `churn-prevention` | ลดการสูญเสียลูกค้า |
| `community-marketing` | สร้าง community |
| `free-tool-strategy` | ใช้ freemium ดึงลูกค้า |
| `revops` | Revenue Operations |
| `sales-enablement` | เครื่องมือช่วยทีมขาย |
| `analytics-tracking` | ตั้งค่าและวัดผล analytics |

### Hybrid Skill (สร้างเอง)
| Skill | ทำอะไร |
|---|---|
| `seo-geo-hybrid` | รวม Traditional SEO + GEO เป็น audit เดียว — แพ็คเกจเด่นที่ขายได้แพงสุด |

### บริหาร Agency (7 skills)
| Skill | ทำอะไร |
|---|---|
| `client-manager` | CRM บริหารลูกค้า |
| `implementation-orchestrator` | แปลงผล audit เป็นแผนทำงาน sprint |
| `skill-evolution` | ระบบเรียนรู้ต่อเนื่อง |
| `slack-notifications` | แจ้งเตือนทาง Slack |
| `discord-notifications` | แจ้งเตือนทาง Discord |
| `flowaccount-billing` | ออกบิล FlowAccount (ระบบบัญชีไทย) |
| `agency-automations` | ระบบ automation อัตโนมัติ |

### ฐานความรู้ (`_evolution/`)
ความจำของ agency ที่สะสมจากงานจริง:
- **Bug log** — ปัญหาที่พบ + สาเหตุ + วิธีแก้
- **Lessons** — บทเรียนจากงานลูกค้าจริง
- **Patterns** — อะไรได้ผล อะไรไม่ได้ผล
- **Changelog** — ประวัติการพัฒนาระบบ

---

## แพ็คเกจบริการ

| แพ็คเกจ | ราคา (บาท) | ใช้ Skills อะไร | เหมาะกับ |
|---------|-----------|----------------|----------|
| **SEO พื้นฐาน** | 15,000-25,000 | seo-audit-detailed + schema + analytics | เว็บมีปัญหาเทคนิค |
| **GEO (AI Search)** | 20,000-35,000 | geo-audit + ai-seo + brand-mentions | อยากให้ AI แนะนำ |
| **SEO-GEO Hybrid** | 35,000-60,000 | seo-geo-hybrid (ครบทั้ง Google + AI) | ลูกค้าใหม่ครบวงจร |
| **ผลิต Content** | 40,000-80,000 | content-strategy + programmatic-seo | ต้องการ content เยอะ |
| **เพิ่ม Conversion** | 25,000-45,000 | page-cro + lead-magnets + email | มี traffic แต่ไม่ convert |
| **แคมเปญเปิดตัว** | 50,000-100,000 | launch-strategy + ad-creative + email | เปิดตัวสินค้าใหม่ |
| **ดูแลรายเดือน** | 40,000-80,000/เดือน | ทุก skill + client-manager | ดูแลต่อเนื่อง |

---

## คุณสมบัติเด่น

- **สองภาษา** — รายงานและ content ทั้งไทยและอังกฤษ
- **ให้คะแนนจากหลักฐาน** — ลูกค้าตรวจสอบได้เอง
- **รายงาน PDF สวย** — กราฟ, แผนภูมิ, ตารางสี
- **ฐานความรู้เฉพาะอุตสาหกรรม** — การแพทย์, โรงแรม, ร้านอาหาร, อสังหาริมทรัพย์
- **บริหารลูกค้าครบวงจร** — ตั้งแต่ lead จนถึงต่อสัญญา
- **เรียนรู้ต่อเนื่อง** — สะสมความรู้จากทุกงาน
- **Slack + Discord** — แจ้งเตือนทีมอัตโนมัติ
- **FlowAccount** — ออกบิลและติดตามการจ่ายเงิน (ระบบบัญชีไทย)
- **ใช้ได้หลาย AI agent** — Claude Code, OpenCode, Cursor, Copilot

---

## เทคโนโลยีที่ใช้

- **Claude Code / OpenCode** skills framework
- **ReportLab** สำหรับสร้าง PDF
- **Python 3** สำหรับ scripts
- ฟอนต์สองภาษา: Sathu (เนื้อหา) + Krungthep (หัวข้อ) สำหรับภาษาไทย

---

## การติดตั้ง

### สำหรับ Claude Code
```bash
git clone git@github.com:ballbadboy/geo-marketing-suite.git ~/.claude/skills-repo
cp -R ~/.claude/skills-repo/* ~/.claude/skills/
pip install reportlab
```

### สำหรับ OpenCode
```bash
git clone git@github.com:ballbadboy/geo-marketing-suite.git ~/.claude/skills-repo
cp -R ~/.claude/skills-repo/* ~/.claude/skills/
```
OpenCode อ่าน skills จาก `~/.claude/skills/` ได้โดยตรง ดูรายละเอียดใน `OPENCODE-USAGE-TH.md`

### ทดสอบ
```bash
# ตรวจ SEO+GEO ครบวงจร
/seo-geo-hybrid https://example.com

# ตรวจ SEO อย่างเดียว
/seo-audit-detailed https://example.com

# ตรวจ GEO อย่างเดียว
/geo-audit https://example.com

# วางแผน content
/content-strategy

# บริหารลูกค้า
/client-manager dashboard
```

---

## เอกสาร

| ไฟล์ | เนื้อหา | ภาษา |
|------|---------|------|
| `TEAM-HANDBOOK-TH.md` | คู่มือทีมฉบับสมบูรณ์ — แพ็คเกจ, วิธีใช้, workflow, ฝึกพนักงาน | ไทย |
| `CHEAT-SHEET-TH.md` | สรุปคำสั่ง — ตารางแก้ปัญหา, สูตรผสม, ราคา | ไทย |
| `OPENCODE-USAGE-TH.md` | วิธีใช้ใน OpenCode | ไทย |
| `TEAM-HANDBOOK.md` | Team handbook ฉบับเต็ม | EN |
| `CHEAT-SHEET.md` | Quick reference | EN |
| `SKILLS-INDEX.md` | รายชื่อ skills ทั้งหมด | EN |

---

## ลิขสิทธิ์

Private — สงวนลิขสิทธิ์ทั้งหมด

Marketing Skills (35 skills) ใช้ลิขสิทธิ์ MIT จาก [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
