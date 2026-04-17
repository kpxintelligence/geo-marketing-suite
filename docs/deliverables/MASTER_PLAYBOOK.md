# GEO Agency Master Playbook
### Generative Engine Optimization — คู่มือตั้งต้นธุรกิจ

> **Version 1.0 | Updated: March 2026**
> สำหรับ 3 กลุ่มผู้อ่าน: เจ้าของธุรกิจ · ลูกค้า · ทีมงาน

---

## สารบัญ

| ส่วน | เนื้อหา | กลุ่มเป้าหมาย |
|------|---------|---------------|
| [Part 1](#part-1-owner-guide) | Owner Guide — ธุรกิจ GEO Agency ทำอย่างไร | เจ้าของ/ผู้บริหาร |
| [Part 2](#part-2-client-guide) | Client Guide — GEO คืออะไร ทำไมลูกค้าต้องสนใจ | ลูกค้า |
| [Part 3](#part-3-team-sop) | Team SOP — ขั้นตอนการทำงานประจำวัน | ทีมงาน |
| [Appendix](#appendix) | Tools Reference, Prompt Library, Templates | ทุกคน |

---

# PART 1: OWNER GUIDE
## คู่มือเจ้าของธุรกิจ GEO Agency

---

## 1.1 Business Model Overview

### GEO Agency คืออะไร

GEO Agency คือบริษัทที่ช่วยธุรกิจให้ **ถูก AI อ้างถึง** เวลาลูกค้าถามคำถามใน ChatGPT, Perplexity, Google Gemini, Claude

**ตัวอย่าง:** เมื่อลูกค้าพิมพ์ "คลินิกสุขภาพที่ดีที่สุดในกรุงเทพ" ใน ChatGPT — ธุรกิจของลูกค้าเราต้องโผล่มา

---

### Revenue Streams (แหล่งรายได้)

```
┌─────────────────────────────────────────────────────┐
│                   REVENUE MODEL                     │
├─────────────────┬───────────────┬───────────────────┤
│ Service         │ Price (THB)   │ Delivery          │
├─────────────────┼───────────────┼───────────────────┤
│ GEO Audit       │ 15,000–25,000 │ 1–3 วัน           │
│ Monthly Retainer│ 20,000–50,000 │ ทุกเดือน          │
│ Content Package │ 30,000+       │ 10 บทความ/เดือน   │
│ Schema Setup    │ 10,000        │ ครั้งเดียว         │
│ Full Agency     │ 80,000+       │ 6 เดือนขึ้นไป     │
└─────────────────┴───────────────┴───────────────────┘
```

---

## 1.2 Service Packages

### Package A: GEO Starter — 15,000 บาท
**เหมาะกับ:** ธุรกิจที่ยังไม่เคยทำ GEO มาก่อน

**ส่งมอบ:**
- [ ] GEO Audit Report (ใช้ `/geo-audit`)
- [ ] Technical Check: robots.txt, AI crawler access (ใช้ `/geo-technical`, `/geo-crawlers`)
- [ ] Schema.org JSON-LD 1 หน้า (ใช้ `/geo-schema`)
- [ ] Citability Score + คำแนะนำ

**เวลา:** 3 วัน

---

### Package B: GEO Growth — 35,000 บาท/เดือน
**เหมาะกับ:** ธุรกิจที่ต้องการเห็นผลต่อเนื่อง

**ส่งมอบ:**
- [ ] รายการ Package A ทั้งหมด
- [ ] 8 บทความ/FAQ/How-to ต่อเดือน (ใช้ `/geo-content-writer`)
- [ ] Competitor Monitor รายเดือน (ใช้ `/geo-competitor`)
- [ ] Citation Monitoring รายเดือน (ใช้ `/geo-monitor`)
- [ ] llms.txt สร้างและ optimize (ใช้ `/geo-llmstxt`)
- [ ] Monthly Report PDF (ใช้ `/geo-report`, `/geo-report-pdf`)

**เวลา:** ต่อเนื่อง ต่ออายุทุก 30 วัน

---

### Package C: GEO Domination — 80,000 บาท/เดือน
**เหมาะกับ:** ธุรกิจระดับ Enterprise หรือ 4+ สาขา

**ส่งมอบ:**
- [ ] รายการ Package B ทั้งหมด
- [ ] Thai + English Bilingual (ใช้ `/geo-multilang`)
- [ ] Brand Mentions Audit (ใช้ `/geo-brand-mentions`)
- [ ] Platform-specific optimization: AI Overviews, Perplexity, Gemini (ใช้ `/geo-platform-optimizer`)
- [ ] RAG Knowledge Base สำหรับ 4 domain (ใช้ `/geo-rag`)
- [ ] Weekly check-in call + Dashboard

**เวลา:** 6 เดือน minimum

---

## 1.3 Target Clients (ลูกค้าเป้าหมาย)

### Domain ที่เราเชี่ยวชาญ (RAG Database พร้อมแล้ว)

| Domain | ตัวอย่างลูกค้า | Pain Point |
|--------|---------------|------------|
| **Medical & Wellness** | คลินิก, โรงพยาบาล, สปา | ไม่ถูก AI แนะนำเวลาคนถามเรื่องสุขภาพ |
| **Pet Care & Hotels** | โรงแรมสัตว์เลี้ยง, สัตวแพทย์ | คู่แข่งติดอันดับใน AI มากกว่า |
| **Premium Dining** | ร้านอาหาร Fine Dining | ไม่ถูก Perplexity แนะนำเวลาคนถาม |
| **Real Estate & Longevity** | โครงการคอนโด, Senior Living | AI ไม่รู้จักแบรนด์ |

---

## 1.4 Client Acquisition (หาลูกค้า)

### Lead Generation Flow

```
1. LinkedIn / Cold Email → ส่ง Free GEO Score (1 หน้า)
2. Free Audit Preview → แสดง Citation Gap ของพวกเขา
3. Proposal Call → นำเสนอ Package ที่เหมาะสม
4. Onboard → ใช้ /geo-onboarding เก็บข้อมูล
5. Deliver → ส่งรายงานและ content ตาม SOP
6. Renew → Monthly Retainer พร้อม Progress Report
```

### Free GEO Score Script (Cold Email)
```
Subject: เว็บไซต์ [ชื่อลูกค้า] ถูก ChatGPT แนะนำไหม?

เราวิเคราะห์เว็บ [URL] พบว่า:
- AI Citability Score: [X]/100
- ไม่มี Schema.org Markup สำหรับ [Business Type]
- llms.txt: ไม่มี
- AI Crawler: [บาง bot ถูกบล็อก]

ขอนัด 15 นาทีเพื่อแสดง Quick Win ไหมครับ?
```

---

## 1.5 Pricing Strategy

### ปัจจัยที่กำหนดราคา

1. **Domain complexity** — Medical/Legal แพงกว่า Dining
2. **Website size** — จำนวนหน้า, ภาษา
3. **Bilingual** — Thai + English บวก 40%
4. **Urgency** — Rush +30%
5. **Brand authority** — ถ้าแบรนด์ใหญ่ต้องทำ Brand Mentions ด้วย

### Negotiation Rules (อย่าลดเกินนี้)
- ลด discount ได้สูงสุด **15%** เท่านั้น
- ถ้าต่อราคา ให้ลด **scope** ไม่ใช่ลดราคา
- Minimum engagement: **3 เดือน** สำหรับ retainer

---

## 1.6 KPIs ที่วัดผลได้

| KPI | วิธีวัด | เครื่องมือ |
|-----|---------|-----------|
| Citation Rate | % คำถามที่ AI กล่าวถึงแบรนด์ | `/geo-monitor` |
| Citability Score | คะแนน 0-100 | `/geo-citability` |
| Schema Coverage | % หน้าที่มี JSON-LD | `/geo-schema` |
| Competitor Gap | ช่องว่างเทียบคู่แข่ง | `/geo-competitor` |
| Content Published | จำนวนบทความที่ publish | `/geo-content-writer` |

---

# PART 2: CLIENT GUIDE
## คู่มือลูกค้า — ทำไมคุณต้องการ GEO

---

## 2.1 GEO คืออะไร

> **Generative Engine Optimization (GEO)** คือการทำให้ธุรกิจของคุณถูก AI แนะนำ เมื่อลูกค้าถามคำถามใน ChatGPT, Perplexity, Google Gemini, Microsoft Copilot

### เปรียบเทียบ SEO vs GEO

| | SEO แบบเดิม | GEO (ใหม่) |
|--|------------|-----------|
| **เป้าหมาย** | ติดอันดับ Google | ถูก AI อ้างอิง |
| **ผู้ใช้** | คนที่ Scroll หาเว็บ | คนที่ถาม AI โดยตรง |
| **ผล** | Click เข้าเว็บ | AI พูดชื่อแบรนด์คุณ |
| **Trend** | ลดลง | เพิ่มขึ้น 300%+ |
| **ตัวชี้วัด** | Ranking, CTR | Citation Rate |

---

## 2.2 ทำไมตอนนี้คือเวลาที่ดีที่สุด

### สถิติสำคัญ (2025–2026)

- **40%** ของ Search Query ในกลุ่มอายุ 18–35 ปีเกิดขึ้นใน AI แล้ว
- **ChatGPT** มีผู้ใช้ 200+ ล้านคน/สัปดาห์
- **Perplexity** เติบโต 400% ใน 12 เดือน
- **Google AI Overviews** ปรากฏใน 50%+ ของ Search Results
- ธุรกิจที่ทำ GEO ตอนนี้จะ **ได้ First-Mover Advantage** ก่อนคู่แข่ง

---

## 2.3 เราทำอะไรให้คุณ

### สิ่งที่ส่งมอบ (Deliverables)

```
GEO Audit Report
├── 📊 Citability Score (0–100)
├── 🤖 AI Crawler Access Analysis
├── 🏷️ Schema.org Markup (JSON-LD)
├── 📄 llms.txt File
├── 📝 Content ที่ AI ชอบอ้างถึง
├── 🌍 Thai + English Version
├── 🔍 Competitor Benchmark
└── 📈 Monthly Progress Report
```

---

## 2.4 ตัวอย่างผลลัพธ์

### Case Study: คลินิกสุขภาพ (ตัวอย่าง)

**ก่อน:**
> ผู้ใช้: "คลินิกสุขภาพที่ดีที่สุดในกรุงเทพมีที่ไหนบ้าง?"
> ChatGPT: แนะนำคลินิก A, B, C — ไม่มีชื่อลูกค้า

**หลัง 3 เดือน:**
> ผู้ใช้: "คลินิกสุขภาพที่ดีที่สุดในกรุงเทพมีที่ไหนบ้าง?"
> ChatGPT: "...รวมถึง **[ชื่อลูกค้า]** ซึ่งเชี่ยวชาญด้าน..."

**ตัวเลข:**
- Citation Rate: 0% → 35%
- Organic mentions in AI: 0 → 12/เดือน
- New client inquiries via AI: +8/เดือน

---

## 2.5 FAQ ลูกค้า

**Q: GEO เห็นผลนานแค่ไหน?**
A: เริ่มเห็นผลใน 4–8 สัปดาห์ ผลเต็มที่ใน 3–6 เดือน

**Q: ทำ SEO อยู่แล้ว ต้องทำ GEO เพิ่มไหม?**
A: ต้อง SEO ช่วย Google เดิม GEO ช่วย AI ใหม่ ทั้งสองเสริมกัน

**Q: ธุรกิจเล็กๆ ก็ทำได้ไหม?**
A: ได้ ธุรกิจเล็กมีโอกาสมากกว่าเพราะคู่แข่งยังไม่ทำ GEO

**Q: ต้องแก้เว็บไซต์เยอะไหม?**
A: ส่วนใหญ่ไม่ต้องแก้ใหญ่ เพิ่ม Schema + llms.txt + content ได้เลย

**Q: วัดผลอย่างไร?**
A: เราส่ง Monthly Report แสดง Citation Rate, Score, Competitor Ranking

---

# PART 3: TEAM SOP
## Standard Operating Procedures — ขั้นตอนการทำงานทีม

---

## 3.1 Workflow ภาพรวม

```
ขั้นตอนการรับลูกค้าใหม่

WEEK 1
├── Day 1-2: Client Onboarding (/geo-onboarding)
├── Day 2-3: Full Audit (/geo-audit, /geo-technical, /geo-crawlers)
├── Day 3-4: Schema + llms.txt (/geo-schema, /geo-llmstxt)
└── Day 5: Audit Report Draft (/geo-report)

WEEK 2
├── Day 1-2: Content Creation (/geo-content-writer, /geo-rag)
├── Day 3: Competitor Analysis (/geo-competitor)
├── Day 4: Bilingual Version (/geo-multilang)
└── Day 5: Final Report + Delivery (/geo-report-pdf)

MONTH 2+ (RETAINER)
├── Week 1: Citation Monitoring (/geo-monitor)
├── Week 2: New Content Batch (/geo-content-writer)
├── Week 3: Competitor Update (/geo-competitor)
└── Week 4: Monthly Report (/geo-report-pdf)
```

---

## 3.2 SOP: รับลูกค้าใหม่ (Week 1, Day 1)

### Step 1: Client Onboarding

**ใครทำ:** Account Manager
**เครื่องมือ:** `/geo-onboarding`
**เวลา:** 45–60 นาที

**ขั้นตอน:**
1. เปิด Claude Code, พิมพ์ `/geo-onboarding`
2. กรอกข้อมูลตามที่ skill ถาม:
   - Business name + URL
   - Industry (เลือกจาก 4 domain ที่มี)
   - Target audience (ไทย/อังกฤษ/ทั้งสอง)
   - Top 3 keywords ที่ต้องการให้ AI แนะนำ
   - Competitor URLs (ถ้ามี)
3. บันทึก output ใน Google Drive ชื่อ `[Client]-onboarding-[date].md`

**Checklist:**
- [ ] ได้รับ access เว็บ (อ่านอย่างเดียว)
- [ ] ได้รับ Google Search Console access (ถ้ามี)
- [ ] ยืนยัน Package ที่ตกลง
- [ ] ตั้ง Deadline ใน Notion

---

## 3.3 SOP: Full GEO Audit (Week 1, Day 2-3)

### Step 2A: Technical Audit

**ใครทำ:** GEO Specialist
**เครื่องมือ:** `/geo-audit`, `/geo-technical`, `/geo-crawlers`
**เวลา:** 2–4 ชั่วโมง

**ขั้นตอน:**
```bash
# ใน Claude Code พิมพ์ตามลำดับ:

/geo-audit [URL ลูกค้า]
# รอ agent วิเคราะห์ 3–5 นาที

/geo-technical [URL ลูกค้า]
# เช็ค Core Web Vitals, mobile, SSR

/geo-crawlers [URL ลูกค้า]
# เช็ค robots.txt, AI crawler access

/geo-citability [URL ลูกค้า]
# คะแนน Citability 0-100
```

**บันทึก output ทั้งหมดใน:** `[Client]/audit/[date]-technical.md`

**Red Flags ที่ต้องรีบแจ้งลูกค้า:**
- Citability Score < 30 → ต้องทำ content ก่อน
- GoogleBot ถูกบล็อก → แจ้ง dev team ทันที
- ไม่มี HTTPS → security issue, บอกลูกค้าทันที
- Page Speed < 50 → note ไว้ใน report

---

### Step 2B: Content & Brand Audit

**เครื่องมือ:** `/geo-content`, `/geo-brand-mentions`

```bash
/geo-content [URL บทความหลัก]
# วิเคราะห์ E-E-A-T score

/geo-brand-mentions [ชื่อแบรนด์ลูกค้า]
# เช็ค brand presence ใน AI-cited sources
```

---

## 3.4 SOP: Schema + llms.txt (Week 1, Day 3-4)

### Step 3: Structured Data Setup

**ใครทำ:** GEO Specialist
**เครื่องมือ:** `/geo-schema`, `/geo-rag`, `/geo-llmstxt`
**เวลา:** 2–3 ชั่วโมง

**ขั้นตอน:**

1. **โหลด RAG Knowledge Base**
   ```
   /geo-rag [URL ลูกค้า]
   ```
   — Skill จะ detect domain อัตโนมัติ (Medical/Pet/Dining/Real Estate)
   — โหลด standards ที่เหมาะสมจาก GEO_RAG_Database/

2. **สร้าง Schema.org JSON-LD**
   ```
   /geo-schema [URL ลูกค้า]
   ```
   — ดู output: LocalBusiness, Organization, FAQ, etc.
   — บันทึกใน `[Client]/schema/[pagename]-schema.json`
   — ส่งให้ dev ติดตั้งใน `<head>` ของแต่ละหน้า

3. **สร้าง llms.txt**
   ```
   /geo-llmstxt [URL ลูกค้า]
   ```
   — บันทึก output เป็น `llms.txt`
   — อัปโหลดที่ `https://[domain]/llms.txt`

**Validation (ตรวจสอบ):**
- ทดสอบ Schema: https://validator.schema.org/
- ทดสอบ llms.txt: เปิด URL ดูว่า return plain text ถูกต้อง

---

## 3.5 SOP: Content Creation (Week 2, Day 1-2)

### Step 4: AI-Optimized Content

**ใครทำ:** Content Writer + GEO Specialist ช่วย review
**เครื่องมือ:** `/geo-content-writer`, `/geo-rag`
**เวลา:** 4–6 ชั่วโมง (สำหรับ 4 บทความ)

**Content Types ที่ AI ชอบอ้างถึง:**

| Type | Format | จำนวน/เดือน |
|------|--------|------------|
| FAQ | Q&A 5–10 ข้อ | 2 ชิ้น |
| How-to Guide | Step-by-step | 2 ชิ้น |
| Definitive Guide | Long-form 1500+ คำ | 2 ชิ้น |
| Comparison | [A] vs [B] | 1 ชิ้น |
| Expert Opinion | Quote + Data | 1 ชิ้น |

**ขั้นตอน:**
```
/geo-rag [URL ลูกค้า]
# โหลด domain knowledge ก่อน

/geo-content-writer
# ระบุ: domain, topic, content type, tone, ภาษา
```

**Quality Checklist ก่อน Publish:**
- [ ] มี Expert Quote หรือ Data Citation
- [ ] มี FAQ ต่อท้ายทุกบทความ
- [ ] มี Schema FAQ Markup
- [ ] ความยาว ≥ 800 คำ (สำหรับ FAQ), ≥ 1,500 คำ (Guide)
- [ ] มีภาษาไทยและอังกฤษ (ถ้า Package C)
- [ ] ลิงก์ Internal ≥ 2 ลิงก์
- [ ] มีชื่อผู้เขียน + Credentials (E-E-A-T)

---

## 3.6 SOP: Competitor Analysis (Week 2, Day 3)

### Step 5: Competitor Intelligence

**ใครทำ:** GEO Specialist
**เครื่องมือ:** `/geo-competitor`
**เวลา:** 1–2 ชั่วโมง

```
/geo-competitor [URL ลูกค้า]
```

**สิ่งที่ต้องบันทึก:**
- Top 5 competitors ที่ AI อ้างถึงบ่อยที่สุด
- Content gap: หัวข้อที่คู่แข่งมีแต่ลูกค้าไม่มี
- Schema gap: markup ที่คู่แข่งมีแต่ลูกค้าขาด
- Authority gap: platforms ที่คู่แข่งอยู่แต่ลูกค้าไม่อยู่

**Output ใช้สำหรับ:**
- วางแผน Content Calendar เดือนถัดไป
- แนะนำ Quick Win ให้ลูกค้า

---

## 3.7 SOP: Monthly Report (สัปดาห์ที่ 4 ของทุกเดือน)

### Step 6: Report Generation

**ใครทำ:** Account Manager
**เครื่องมือ:** `/geo-monitor`, `/geo-report`, `/geo-report-pdf`
**เวลา:** 2–3 ชั่วโมง

**ขั้นตอน:**

1. **Citation Monitoring**
   ```
   /geo-monitor [ชื่อแบรนด์ลูกค้า]
   ```
   — ตรวจสอบว่า AI กล่าวถึงแบรนด์ใน queries ไหนบ้าง
   — บันทึก Citation Rate ของเดือนนี้

2. **Compile Report**
   ```
   /geo-report [Client Name] [Month]
   ```
   — รวม: Citability Score, Content Published, Citations, Competitor Rank

3. **Export PDF**
   ```
   /geo-report-pdf [report data]
   ```
   — บันทึกที่ `[Client]/reports/[Month]-report.pdf`
   — ส่งให้ลูกค้าทาง Email ก่อนสิ้นเดือน

**Metrics Dashboard (อัปเดตทุกเดือน):**

| Metric | Month 1 | Month 2 | Month 3 | Target |
|--------|---------|---------|---------|--------|
| Citability Score | — | — | — | > 70 |
| Citation Rate (%) | — | — | — | > 20% |
| Content Published | — | — | — | 8/เดือน |
| Schema Coverage (%) | — | — | — | > 80% |
| Competitor Rank | — | — | — | Top 3 |

---

## 3.8 Bilingual Workflow (Package C เท่านั้น)

**ใครทำ:** GEO Specialist + Thai Content Reviewer
**เครื่องมือ:** `/geo-multilang`
**เวลา:** เพิ่ม 40% ของเวลาปกติ

```
/geo-multilang [URL หรือ content ที่ต้องการ]
```

**Output ที่ได้:**
- Schema.org ภาษาไทย + อังกฤษ
- FAQ ทั้ง 2 ภาษา
- llms.txt bilingual version

**Thai-specific Requirements:**
- ใช้ PDPA-compliant language (พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล)
- อ้างอิง Thai regulatory bodies (สธ., อ.ย. สำหรับ Medical)
- Thai currency (บาท) ใน PriceSpecification Schema
- Thai phone format: +66-XX-XXXX-XXXX

---

## 3.9 กฎการสื่อสารกับลูกค้า

### DOs ✅
- อัปเดต progress ทุก **3 วัน** ระหว่าง project
- ส่ง report **ก่อนสิ้นเดือน 5 วัน**
- ใช้ภาษาเข้าใจง่าย ไม่ศัพท์เทคนิคเกินไป
- แนบ Screenshot เป็นหลักฐานเสมอ
- ตอบ LINE/Email ภายใน **2 ชั่วโมง** ในเวลาทำการ

### DON'Ts ❌
- อย่าสัญญาผลลัพธ์เป็นตัวเลขที่แน่นอน (เช่น "รับประกัน 100 citations")
- อย่าแก้ไขเว็บโดยตรงโดยไม่ได้รับ approval
- อย่า publish content โดยไม่ผ่าน Client Review
- อย่าลดราคาเกิน 15% โดยไม่ผ่าน Manager

---

# APPENDIX
## ข้อมูลอ้างอิงและ Templates

---

## A1: Skill Reference Card

| Skill | Command | ใช้เมื่อ |
|-------|---------|---------|
| Full Audit | `/geo-audit` | เริ่ม project ใหม่ |
| Technical Check | `/geo-technical` | ตรวจ performance/security |
| AI Crawler | `/geo-crawlers` | ตรวจ bot access |
| Schema Generator | `/geo-schema` | สร้าง JSON-LD |
| llms.txt | `/geo-llmstxt` | สร้างไฟล์ AI guide |
| Content Audit | `/geo-content` | ประเมิน E-E-A-T |
| Content Writer | `/geo-content-writer` | สร้าง content ใหม่ |
| RAG Loader | `/geo-rag` | โหลด domain knowledge |
| Competitor Intel | `/geo-competitor` | วิเคราะห์คู่แข่ง |
| Brand Mentions | `/geo-brand-mentions` | ตรวจ brand visibility |
| Citation Monitor | `/geo-monitor` | track AI citations |
| Platform Optimizer | `/geo-platform-optimizer` | optimize per AI platform |
| Bilingual | `/geo-multilang` | Thai + English |
| Citability Score | `/geo-citability` | คะแนน AI readiness |
| Onboarding | `/geo-onboarding` | เก็บข้อมูลลูกค้าใหม่ |
| Text Report | `/geo-report` | สรุป text report |
| PDF Report | `/geo-report-pdf` | export PDF สำหรับลูกค้า |

---

## A2: Folder Structure (ต่อลูกค้า 1 ราย)

```
[ClientName]/
├── 00_onboarding/
│   └── intake-form.md
├── 01_audit/
│   ├── technical-audit.md
│   ├── content-audit.md
│   └── competitor-analysis.md
├── 02_schema/
│   ├── homepage-schema.json
│   ├── service-schema.json
│   └── faq-schema.json
├── 03_llmstxt/
│   └── llms.txt
├── 04_content/
│   ├── faq-article-1.md
│   ├── howto-guide-1.md
│   └── [content...]
├── 05_reports/
│   ├── 2026-01-report.pdf
│   └── 2026-02-report.pdf
└── README.md ← ข้อมูลสรุปลูกค้า
```

---

## A3: Monthly Retainer Checklist

```
เดือนที่ [N] — [Client Name]

WEEK 1: Monitoring
□ Run /geo-monitor — บันทึก citation rate
□ เช็ค Google Search Console (ถ้ามี access)
□ อัปเดต competitor tracking

WEEK 2: Content
□ สร้าง 4 บทความ (/geo-content-writer)
□ Content review โดย specialist
□ Client approval
□ Publish + Schema markup

WEEK 3: Optimization
□ Schema update (/geo-schema)
□ llms.txt review (/geo-llmstxt)
□ Platform-specific checks (/geo-platform-optimizer)

WEEK 4: Reporting
□ Compile all metrics
□ Generate report (/geo-report)
□ Export PDF (/geo-report-pdf)
□ ส่งให้ลูกค้าภายใน 25 ของเดือน
□ Schedule renewal call (ถ้าครบ 3 เดือน)
```

---

## A4: Onboarding Email Template

```
Subject: ยินดีต้อนรับสู่ GEO Optimization — [ชื่อลูกค้า] 🎉

สวัสดีคุณ [ชื่อ],

ขอบคุณที่ไว้วางใจให้เราดูแล GEO Strategy ของ [ชื่อธุรกิจ]

นี่คือสิ่งที่จะเกิดขึ้นใน 2 สัปดาห์แรก:

📅 Week 1:
- วันที่ [X]: GEO Audit เสร็จสมบูรณ์
- วันที่ [X]: Schema.org + llms.txt ติดตั้งแล้ว
- วันที่ [X]: Audit Report ส่งให้รีวิว

📝 Week 2:
- [X] บทความ GEO-optimized content
- Competitor Analysis Report
- Monthly Tracking Dashboard

ช่องทางติดต่อ:
- LINE: [ID]
- Email: [email]
- เวลาตอบ: จ-ศ 9:00–18:00

ขอให้โชคดีครับ/ค่ะ,
[ชื่อ Account Manager]
GEO Optimization Agency
```

---

## A5: Proposal Template (ย่อ)

```markdown
# GEO Optimization Proposal
## สำหรับ: [ชื่อลูกค้า]

### ปัญหาที่พบ
- Citability Score: [X]/100 (ต่ำกว่า benchmark [Y])
- ไม่มี Schema.org Markup
- [X] คู่แข่งถูก AI แนะนำแทนคุณ

### สิ่งที่เราจะทำ
[รายการ deliverables ตาม Package]

### ผลลัพธ์ที่คาดหวัง (3 เดือน)
- Citability Score: [X] → >70
- Citation Rate: 0% → 20%+
- Content: [X] บทความ

### ราคา
Package [A/B/C]: [ราคา] บาท/เดือน
ระยะเวลาขั้นต่ำ: 3 เดือน

[ลายเซ็นต์ + วันที่]
```

---

## A6: Domain-Specific Standards Quick Reference

| Domain | Key Schema Types | AI Concern | Thai Regulation |
|--------|-----------------|------------|----------------|
| Medical & Wellness | MedicalClinic, Physician, MedicalCondition | E-E-A-T critical, Medical Advice disclaimer | สธ., อ.ย. |
| Pet Care & Hotels | VeterinaryCare, LocalBusiness, PetStore | Pet safety, Vet credentials | กรมปศุสัตว์ |
| Premium Dining | Restaurant, FoodEstablishment, MenuItem | Halal/Allergy, Hygiene | อ.ส.ม. |
| Real Estate | RealEstateAgent, Residence, Offer | EIR compliance, Price transparency | ก.ร.ม. |

---

*Master Playbook v1.0 | GEO Optimization Agency | Updated March 2026*
*ห้ามแชร์ภายนอกองค์กรโดยไม่ได้รับอนุญาต*
