# คู่มือปฏิบัติงาน — GEO + Marketing Agency Suite
# Operations Manual — GEO + Marketing Agency Suite

**เวอร์ชัน:** 1.0
**อัปเดตล่าสุด:** 2026-03-09

---

## สารบัญ / Table of Contents

1. [ภาพรวมระบบ / System Overview](#1-ภาพรวมระบบ--system-overview)
2. [ขั้นตอนการทำงานทั้งหมด / Complete Workflow](#2-ขั้นตอนการทำงานทั้งหมด--complete-workflow)
3. [Phase 1: รับลูกค้าใหม่ / Client Onboarding](#3-phase-1-รับลูกค้าใหม่--client-onboarding)
4. [Phase 2: วิเคราะห์ปัญหา / Audit & Diagnosis](#4-phase-2-วิเคราะห์ปัญหา--audit--diagnosis)
5. [Phase 3: วางแผนงาน / Implementation Planning](#5-phase-3-วางแผนงาน--implementation-planning)
6. [Phase 4: ลงมือทำ / Execution](#6-phase-4-ลงมือทำ--execution)
7. [Phase 5: ส่งรายงาน / Report Delivery](#7-phase-5-ส่งรายงาน--report-delivery)
8. [Phase 6: ติดตามผล / Ongoing Management](#8-phase-6-ติดตามผล--ongoing-management)
9. [Phase 7: เรียนรู้และปรับปรุง / Learning & Improvement](#9-phase-7-เรียนรู้และปรับปรุง--learning--improvement)
10. [คำสั่งด่วน / Quick Reference](#10-คำสั่งด่วน--quick-reference)
11. [สถานการณ์ตัวอย่าง / Example Scenarios](#11-สถานการณ์ตัวอย่าง--example-scenarios)
12. [FAQ / คำถามที่พบบ่อย](#12-faq--คำถามที่พบบ่อย)
13. [Appendix A: คำอธิบาย Marketing Skills / Marketing Skills Reference](#13-appendix-a-คำอธิบาย-marketing-skills--marketing-skills-reference)
14. [Appendix B: โครงสร้างโฟลเดอร์ / Folder Structure](#appendix-b-โครงสร้างโฟลเดอร์--folder-structure)

---

## 1. ภาพรวมระบบ / System Overview

### ระบบทำอะไรได้บ้าง?

ระบบนี้คือชุดเครื่องมือ AI สำหรับรันเอเจนซี่ GEO + SEO + Marketing เต็มรูปแบบ ประกอบด้วย **96 skills** แบ่งเป็น:

| กลุ่ม | จำนวน | หน้าที่ |
|---|---|---|
| **GEO Skills** | 18 | เพิ่มการมองเห็นในระบบ AI Search (ChatGPT, Perplexity, Gemini, Google AI Overviews) |
| **Marketing Skills** | 17 | วิเคราะห์และทำ Digital Marketing ครบวงจร |
| **SEO + Marketing Skills** | 35 | Traditional SEO เชิงลึก, CRO, Content, Email, กลยุทธ์ (จาก Corey Haines) |
| **Hybrid Skill** | 1 | รวม Traditional SEO + GEO เป็น audit เดียว |
| **Agency Operations** | 7 | บริหารลูกค้า, จัดแผนงาน, เรียนรู้จากงานจริง, แจ้งเตือน, ออกบิล |

### ข้อกำหนดเบื้องต้น / Prerequisites

- **Claude Code** (CLI) ติดตั้งแล้ว
- **Python 3** + `pip install reportlab` (สำหรับสร้าง PDF)
- Skill files อยู่ที่ `~/.claude/skills/`
- Mac (สำหรับ Thai fonts: Sathu + Krungthep มีในระบบอยู่แล้ว)

### กฎสำคัญ 3 ข้อ / 3 Golden Rules

> **กฎ 1:** ต้อง Onboarding ก่อน Audit เสมอ — ไม่มี context = ผลวิเคราะห์กว้างเกินไป
> **กฎ 2:** ห้ามแต่งข้อมูลลูกค้า — ถ้าไม่รู้ ใส่ "PENDING" แล้วถามลูกค้าทีหลัง
> **กฎ 3:** ถามลูกค้าทีละ 2-3 คำถาม — ไม่ถล่มคำถาม 20 ข้อรวด

---

## 2. ขั้นตอนการทำงานทั้งหมด / Complete Workflow

```
┌──────────────────────────────────────────────────────────┐
│                    AGENCY WORKFLOW                         │
│                                                          │
│   ① Onboarding ──→ ② Audit ──→ ③ Plan ──→ ④ Execute    │
│        ↑                                      │          │
│        │           ⑤ Report ←── ⑥ Monitor ←──┘          │
│        │                │                                │
│        └──── ⑦ Learn ←──┘                               │
└──────────────────────────────────────────────────────────┘
```

| Phase | Skill | ระยะเวลา | ผลลัพธ์ |
|---|---|---|---|
| ① Onboarding | `geo-onboarding` / `market-onboarding` | 30-60 นาที | profile.md, baseline audit |
| ② Audit | `geo-audit` / `market-audit` | 15-30 นาที | รายงานวิเคราะห์ + คะแนน |
| ③ Plan | `implementation-orchestrator` | 10-15 นาที | แผน sprint + task routing |
| ④ Execute | skill เฉพาะทาง (schema, content, etc.) | ตามแผน | deliverables ต่างๆ |
| ⑤ Report | `geo-report-pdf` / `market-report-pdf` | 5-10 นาที | PDF รายงานส่งลูกค้า |
| ⑥ Monitor | `client-manager` + `geo-monitor` | ทุกเดือน | dashboard + citation tracking |
| ⑦ Learn | `skill-evolution` | ทุกงาน + ทุก 3 เดือน | lessons + code improvements |

---

## 3. Phase 1: รับลูกค้าใหม่ / Client Onboarding

### เมื่อไหร่ต้องใช้?
- ลูกค้าใหม่ทุกราย ไม่ว่าจะเป็นงาน GEO หรือ Marketing

### 3.1 GEO Client — ลูกค้าที่ต้องการเพิ่มการมองเห็นใน AI Search

**คำสั่ง:**
```
/geo-onboarding
```

**ระบบจะถามข้อมูลทีละ block (2-3 คำถาม/รอบ):**

| Block | คำถาม | ตัวอย่างคำตอบ |
|---|---|---|
| 1. ธุรกิจ | ชื่อธุรกิจ, URL, ประเภท | "ABC Clinic, abc-clinic.com, คลินิกเสริมความงาม" |
| 2. บริการ | บริการหลัก, จุดเด่น, credentials | "ฉีดผิว, Botox, มีใบรับรอง อย." |
| 3. ที่ตั้ง | ที่ตั้ง, พื้นที่ให้บริการ | "สุขุมวิท 55, ให้บริการทั่ว กทม." |
| 4. ดิจิทัล | Social media, รีวิว, โฆษณา | "IG 50K followers, Google Reviews 4.8" |
| 5. เป้าหมาย | เป้าหมายหลัก, KPI ที่ต้องการ | "อยากให้ ChatGPT แนะนำเวลาคนถาม" |

**สิ่งที่ระบบจะสร้างให้:**
- `clients/abc-clinic/profile.md` — ข้อมูลลูกค้าทั้งหมด
- `clients/abc-clinic/baseline-audit.md` — คะแนนเริ่มต้น /12
- `clients/abc-clinic/assets/` — โฟลเดอร์เก็บไฟล์
- `clients/abc-clinic/citation-history.json` — ประวัติ AI citation

**เคล็ดลับ:**
- ถ้าลูกค้าไม่มีข้อมูลบางอย่าง → ระบบจะใส่ "PENDING" ไว้ให้
- ระบบจะ detect domain อัตโนมัติ (Medical, Pet Care, Dining, Real Estate)
- ใช้โฟลเดอร์ `clients/[slug]/` ร่วมกันระหว่าง GEO และ Marketing

### 3.2 Marketing Client — ลูกค้าที่ต้องการทำ Digital Marketing

**คำสั่ง:**
```
/market-onboarding
```

**ข้อมูลเพิ่มเติมที่ถามนอกเหนือจาก GEO:**

| หัวข้อ | คำถาม | ทำไมต้องรู้ |
|---|---|---|
| Business Model | B2B หรือ B2C? | กลยุทธ์ต่างกันมาก |
| ช่องทางปัจจุบัน | ใช้ช่องทางไหนอยู่? | รู้จุดเริ่มต้น |
| งบประมาณ | งบ marketing ต่อเดือน | กำหนดขอบเขตงาน |
| เป้าหมาย | Leads, Sales, Awareness? | วางแผนให้ตรงเป้า |

**ระบบจะประเมิน Marketing Maturity Level:**

| Level | ชื่อ | ลักษณะ |
|---|---|---|
| 1 | Startup | ยังไม่มี marketing, เริ่มจากศูนย์ |
| 2 | Foundation | มีเว็บ + social แต่ไม่มีแผน |
| 3 | Growing | มีแผน marketing แต่ยังไม่ optimize |
| 4 | Established | ทำ marketing ครบ มีข้อมูล |
| 5 | Advanced | Data-driven, automated, scale ได้ |

### 3.3 ลูกค้าที่ต้องการทั้ง GEO + Marketing

**ทำ onboarding ครั้งเดียว** — ระบบใช้โฟลเดอร์เดียวกัน:
```
/geo-onboarding        ← ทำอันนี้ก่อน (สร้าง folder + profile)
/market-onboarding     ← ทำต่อ (เพิ่มข้อมูล marketing ใน folder เดิม)
```

---

## 4. Phase 2: วิเคราะห์ปัญหา / Audit & Diagnosis

### 4.1 GEO Audit — ตรวจสอบการมองเห็นใน AI Search

**คำสั่ง:**
```
/geo-audit https://example.com
```

**ระบบจะรัน 5 subagents พร้อมกัน:**

| Subagent | ตรวจอะไร | น้ำหนัก |
|---|---|---|
| AI Citability | ความสามารถในการถูก AI อ้างอิง | 25% |
| Brand Authority | การมีตัวตนใน Wikipedia, LinkedIn, YouTube | 20% |
| Content E-E-A-T | คุณภาพเนื้อหา (Experience, Expertise, Authority, Trust) | 20% |
| Technical | Crawlability, speed, security, mobile | 15% |
| Schema | Structured data (JSON-LD) | 10% |
| Platform | ความพร้อมสำหรับแต่ละ AI platform | 10% |

**ผลลัพธ์ = GEO Score 0-100:**

| คะแนน | ระดับ | ความหมาย |
|---|---|---|
| 85-100 | 🟢 Excellent | พร้อมสำหรับ AI Search |
| 70-84 | 🟢 Good | ดี แต่ยังปรับปรุงได้ |
| 55-69 | 🟡 Moderate | ปานกลาง มีงานต้องทำ |
| 40-54 | 🟠 Below Average | ต่ำกว่าค่าเฉลี่ย ต้องเร่งแก้ |
| 0-39 | 🔴 Needs Attention | วิกฤต ต้องแก้ด่วน |

**ไฟล์ที่ได้:** `GEO-AUDIT-REPORT.md`

### 4.2 Marketing Audit — ตรวจสอบสถานะ Digital Marketing

**คำสั่ง:**
```
/market audit https://example.com
```

**ระบบจะรัน 5 subagents พร้อมกัน:**

| Subagent | ตรวจอะไร | น้ำหนัก |
|---|---|---|
| Content & Messaging | คุณภาพ copy, value proposition | 25% |
| Conversion | CTA, landing page, UX | 20% |
| SEO | Organic search, keywords, backlinks | 20% |
| Competitive | คู่แข่ง, ตลาด, positioning | 15% |
| Brand & Trust | ความน่าเชื่อถือ, social proof | 10% |
| Growth | Scalability, automation readiness | 10% |

**ไฟล์ที่ได้:** `MARKETING-AUDIT.md`

### 4.3 SEO Audit เชิงลึก — ตรวจ Technical + On-page SEO

**คำสั่ง:**
```
/seo-audit-detailed https://example.com
```

**สิ่งที่ตรวจ (เรียงตามลำดับสำคัญ):**

| ลำดับ | หัวข้อ | ตรวจอะไร |
|---|---|---|
| 1 | Crawlability & Indexation | robots.txt, sitemap, index status, crawl budget |
| 2 | Technical Foundations | Core Web Vitals (LCP, INP, CLS), HTTPS, mobile-friendly |
| 3 | On-Page Optimization | title tags, meta descriptions, headings (H1-H6), URL structure |
| 4 | Content Quality | E-E-A-T, thin content, keyword targeting, content depth |
| 5 | Authority & Links | internal linking, orphan pages, anchor text |

**ผลลัพธ์:** รายงานจัดลำดับ — Critical → High → Medium → Low พร้อมวิธีแก้เฉพาะจุด

**ใช้เมื่อ:** ลูกค้าบอก "ทำไมไม่ติดอันดับ", "traffic ดรอป", "Google update โดน"

### 4.4 SEO-GEO Hybrid Audit — ตรวจครบทั้ง Google + AI

**คำสั่ง:**
```
/seo-geo-hybrid https://example.com
```

**ระบบจะรัน 3 เฟส:**

| เฟส | ทำอะไร | ใช้ Skill |
|---|---|---|
| 1. Traditional SEO | ตรวจ technical + on-page + content | seo-audit-detailed |
| 2. GEO (AI Search) | ตรวจ AI citability + brand mentions | geo-audit |
| 3. Synthesis | รวมผล + หาจุดเชื่อม + วาง roadmap | seo-geo-hybrid |

**ผลลัพธ์:**
- SEO Score + GEO Score แยกกัน
- จุดที่ทั้งสองช่องทางเสริมกัน (synergies)
- Roadmap 90 วันแบบรวม

**แพ็คเกจเด่นที่ขายได้แพงสุด:** 35,000-60,000 บาท

**ประโยคขายงาน:**
> "Agency ส่วนใหญ่ทำแค่ SEO หรือ GEO เราทำทั้งคู่ — ดึง traffic จากทั้ง Google และ AI อย่าง ChatGPT"

### 4.5 Quick Audit — ตรวจด่วน 60 วินาที

สำหรับ prospect ที่ยังไม่ได้เป็นลูกค้า หรือต้องการ preview:
```
/geo quick https://example.com     ← GEO snapshot
/market quick https://example.com  ← Marketing snapshot
```

ได้ผลสรุปแบบย่อใน 1 นาที ใช้ปิดการขายได้

### 4.6 Audit เฉพาะด้าน

ไม่ต้อง audit ทั้งหมดก็ได้ — เลือกเฉพาะด้าน:

```
/geo citability https://example.com    ← เช็ค AI citation readiness
/geo crawlers https://example.com      ← เช็คว่า AI bots เข้าถึงได้ไหม
/geo schema https://example.com        ← เช็ค structured data
/geo technical https://example.com     ← เช็ค technical SEO
/geo content https://example.com       ← เช็คคุณภาพเนื้อหา
/geo brands https://example.com        ← เช็ค brand mentions
/geo llmstxt https://example.com       ← เช็ค/สร้าง llms.txt
/geo platforms https://example.com     ← เช็คความพร้อมแต่ละ platform
```

---

## 5. Phase 3: วางแผนงาน / Implementation Planning

### เมื่อไหร่ต้องใช้?
- หลังจาก audit เสร็จ มี findings แล้ว ต้องวางแผนว่าจะแก้อะไรก่อน

**คำสั่ง:**
```
/implementation-orchestrator --client abc-clinic
```

### ระบบทำอะไร?

1. **ดึงข้อมูล** — อ่าน profile + baseline + audit results ของลูกค้า
2. **ดึง action items** — รวม findings จากทั้ง GEO + Marketing audit
3. **จัดลำดับ** — ใช้สูตร `Priority = Impact × (6 - Effort)`
   - Impact สูง + Effort ต่ำ = ทำก่อน
   - Impact ต่ำ + Effort สูง = ทำทีหลัง
4. **แบ่ง Sprint:**

| Sprint | ชื่อ | ระยะเวลา | ตัวอย่างงาน |
|---|---|---|---|
| Sprint 0 | Quick Wins | สัปดาห์ที่ 1 | แก้ schema, เพิ่ม llms.txt, แก้ robots.txt |
| Sprint 1 | Foundation | สัปดาห์ที่ 2-3 | Technical SEO, crawler access, security |
| Sprint 2 | Content | สัปดาห์ที่ 4-5 | E-E-A-T content, FAQ, brand mentions |
| Sprint 3 | Optimization | สัปดาห์ที่ 6-7 | Platform optimization, citation improvement |
| Sprint 4 | Scale | สัปดาห์ที่ 8+ | Automation, monitoring, expansion |

5. **สร้าง runbook** — คำสั่ง skill ที่ต้องรันสำหรับแต่ละ task (copy-paste ได้เลย)

**ไฟล์ที่ได้:**
- `clients/abc-clinic/implementation-plan.md` — แผนงานทั้งหมด
- `clients/abc-clinic/sprint-log.md` — log ความคืบหน้า

### อัปเดตความคืบหน้า

```
/implementation-orchestrator --update --client abc-clinic
```

### รีวิวรายเดือน

```
/implementation-orchestrator --review --client abc-clinic
```

---

## 6. Phase 4: ลงมือทำ / Execution

### ทำตาม implementation plan — แต่ละ task มีคำสั่ง skill พร้อมรัน

### 6.1 GEO Execution Skills

| งาน | คำสั่ง | ผลลัพธ์ |
|---|---|---|
| สร้าง/แก้ Schema | `/geo schema https://example.com` | JSON-LD code พร้อมวาง |
| สร้าง llms.txt | `/geo llmstxt https://example.com` | llms.txt file |
| แก้ AI Crawler access | `/geo crawlers https://example.com` | robots.txt recommendations |
| เขียน content GEO-ready | `/geo-content-writer` | FAQ, How-to, Articles |
| สร้าง schema ภาษาไทย+อังกฤษ | `/geo-multilang` | Bilingual JSON-LD |
| ใช้ domain knowledge | `/geo-rag` | Schema ที่ถูกต้องตาม domain |
| เช็คคู่แข่ง | `/geo-competitor https://competitor.com` | Gap analysis |
| ติดตาม AI citation | `/geo-monitor` | Citation report |
| Optimize แต่ละ platform | `/geo-platform-optimizer` | Platform-specific fixes |

### 6.2 SEO Execution Skills (จาก Corey Haines)

| งาน | คำสั่ง | ผลลัพธ์ |
|---|---|---|
| ตรวจ Technical + On-page SEO | `/seo-audit-detailed https://example.com` | รายงาน SEO เชิงลึก |
| เชื่อม SEO กับ AI Search | `/ai-seo` | กลยุทธ์ AI citation + SEO |
| สร้างหน้าเว็บจำนวนมาก | `/programmatic-seo` | Template + data strategy |
| ใส่ Structured Data | `/schema-markup` | JSON-LD implementation guide |
| ออกแบบโครงสร้างเว็บ | `/site-architecture` | URL structure + navigation |
| วางแผน content | `/content-strategy` | ปฏิทิน 3-6 เดือน |
| เขียน copy ที่ขายได้ | `/copywriting` | Sales copy + rationale |
| แก้ไข copy | `/copy-editing` | Copy ที่ชัดเจนขึ้น |
| สร้างชิ้นงานโฆษณา | `/ad-creative` | Ad copy + creative brief |
| Content สำหรับ Social | `/social-content` | ปฏิทิน social 30 วัน |
| Cold email หาลูกค้า | `/cold-email` | ลำดับ 3-5 email |
| Email sequence | `/email-sequence` | ลำดับ 5-7 email nurture |
| สร้าง lead magnet | `/lead-magnets` | ของแถมเก็บ email |
| ปรับหน้าเว็บให้ convert | `/page-cro` | CRO recommendations |
| ปรับ flow สมัคร | `/signup-flow-cro` | Signup optimization |
| ปรับฟอร์ม | `/form-cro` | Form optimization |
| ปรับ popup | `/popup-cro` | Popup strategy |
| ปรับ onboarding | `/onboarding-cro` | Onboarding flow |
| ปรับ paywall | `/paywall-upgrade-cro` | Upgrade optimization |
| A/B test | `/ab-test-setup` | Test design + implementation |
| วิเคราะห์คู่แข่ง | `/competitor-alternatives` | Gap analysis |
| วิจัยลูกค้า | `/customer-research` | Customer insights |
| จิตวิทยาการตลาด | `/marketing-psychology` | Psychology recommendations |
| ไอเดียแคมเปญ | `/marketing-ideas` | 10-20 campaign ideas |
| กลยุทธ์ราคา | `/pricing-strategy` | Pricing recommendations |
| แผนเปิดตัว | `/launch-strategy` | Launch playbook |
| แนะนำเพื่อน | `/referral-program` | Referral program design |
| ลดการสูญเสียลูกค้า | `/churn-prevention` | Churn prevention playbook |
| สร้าง community | `/community-marketing` | Community strategy |
| Freemium ดึงลูกค้า | `/free-tool-strategy` | Free tool strategy |
| Revenue Operations | `/revops` | RevOps optimization |
| เครื่องมือทีมขาย | `/sales-enablement` | Sales toolkit |
| วัดผล analytics | `/analytics-tracking` | GA4 setup + tracking plan |

### 6.3 Marketing Execution Skills

| งาน | คำสั่ง | ผลลัพธ์ |
|---|---|---|
| เขียน/วิเคราะห์ copy | `/market copy https://example.com` | Optimized copy |
| สร้าง email sequences | `/market emails` | Welcome, Nurture, Launch emails |
| วางแผน social media | `/market social` | Content calendar 30 วัน |
| สร้าง ads | `/market ads` | Ad creative + copy |
| วิเคราะห์ funnel | `/market funnel https://example.com` | Funnel optimization plan |
| วิเคราะห์ landing page | `/market landing https://example.com` | CRO recommendations |
| สร้าง launch plan | `/market launch` | Launch playbook |
| วิเคราะห์คู่แข่ง | `/market competitors` | Competitive intelligence |
| วิเคราะห์ brand voice | `/market brand` | Brand guidelines |
| SEO content audit | `/market seo` | SEO content recommendations |

### 6.3 ตัวอย่างการทำงานตาม Sprint 0 (Quick Wins)

```
# Task 1: เพิ่ม Organization Schema
/geo schema https://abc-clinic.com
→ ได้ JSON-LD code → ส่งให้ dev วางในเว็บ

# Task 2: สร้าง llms.txt
/geo llmstxt https://abc-clinic.com
→ ได้ llms.txt → upload ไว้ที่ root ของเว็บ

# Task 3: เปิด AI Crawlers
/geo crawlers https://abc-clinic.com
→ ได้ robots.txt recommendations → ส่งให้ dev แก้

# Task 4: อัปเดตสถานะ
/implementation-orchestrator --update --client abc-clinic
→ mark tasks เป็น done
```

---

## 7. Phase 5: ส่งรายงาน / Report Delivery

### 7.1 สร้างรายงาน GEO (PDF)

**คำสั่ง:**
```
/geo-report-pdf https://example.com
```

**รายงานประกอบด้วย:**

| หน้า | เนื้อหา |
|---|---|
| หน้าปก | GEO Score gauge + verdict (ภาษาไทย+อังกฤษ) |
| Score Breakdown | Bar chart แสดงคะแนนแต่ละด้าน |
| Evidence Rubric | "How We Scored This" — PASS/FAIL พร้อมหลักฐาน |
| Verify Yourself | ลิงก์เครื่องมือฟรีให้ลูกค้าตรวจสอบเอง |
| AI Platform Readiness | แสดงความพร้อมสำหรับ ChatGPT, Gemini, Perplexity |
| AI Crawler Access | ตารางแสดง Allow/Block แต่ละ bot |
| Key Findings | ปัญหาที่พบ + severity (Critical/High/Medium/Low) |
| Action Plan | แผนงานจัดลำดับความสำคัญ |
| Methodology | วิธีการให้คะแนน + glossary |

**ภาษา:**
```
/geo-report-pdf --lang en     ← ภาษาอังกฤษ
/geo-report-pdf --lang th     ← ภาษาไทย
/geo-report-pdf --lang both   ← สองภาษา (default สำหรับลูกค้าไทย)
```

### 7.2 สร้างรายงาน Marketing (PDF)

**คำสั่ง:**
```
/market report-pdf https://example.com
```

**รายงานประกอบด้วย:**

| หน้า | เนื้อหา |
|---|---|
| หน้าปก | Marketing Score gauge |
| Score Breakdown | 6 categories bar chart |
| Key Findings | ปัญหาที่พบ + severity |
| Action Plan | แผนงานจัดลำดับ |
| Competitive Landscape | เปรียบเทียบคู่แข่ง (ถ้ามีข้อมูล) |
| Methodology | วิธีการให้คะแนน |

### 7.3 สร้างรายงาน Markdown (สำหรับใช้ภายใน)

```
/geo-report https://example.com      ← GEO report (Markdown, 40-80 หน้า)
/market report https://example.com   ← Marketing report (Markdown)
```

### 7.4 สร้าง Proposal สำหรับลูกค้าใหม่

```
/market proposal
```
→ สร้าง proposal แบบ professional พร้อมราคาและ scope of work

### 7.5 เคล็ดลับการส่งรายงาน

- **ส่ง PDF** ให้ลูกค้าเสมอ (ไม่ใช่ Markdown) — ดูเป็นมืออาชีพกว่า
- **Evidence section** ทำให้ลูกค้าเชื่อ — ชี้ให้ดู "Verify Yourself" links
- **Frame เป็น opportunity** ไม่ใช่ criticism — "มีโอกาสปรับปรุง" ไม่ใช่ "เว็บคุณแย่"
- **เน้น Quick Wins** ในการประชุม — แสดงให้เห็นว่าแก้ได้เร็ว
- **ใช้คะแนนเป็น baseline** — "ตอนนี้ 42/100 เป้าหมาย 3 เดือน = 70+"

---

## 8. Phase 6: ติดตามผล / Ongoing Management

### 8.1 Client Manager — ศูนย์บัญชาการ

**Dashboard — ดูลูกค้าทั้งหมด:**
```
/client-manager dashboard
```
แสดง: ชื่อลูกค้า, สถานะ, health score (🔴🟡🟢), next action

**ดูรายละเอียดลูกค้า:**
```
/client-manager --client abc-clinic
```
แสดง: ข้อมูลทั้งหมด, timeline, deliverables, คะแนนเทียบกับ baseline

**บันทึกการสื่อสาร:**
```
/client-manager --log abc-clinic
```
→ บันทึกว่าคุยอะไร, ส่งอะไร, action items ต่อไป

**เช็คลูกค้าที่มีปัญหา:**
```
/client-manager --alerts
```
→ แสดงลูกค้าที่:
- ไม่ได้ส่ง deliverable เกิน 2 สัปดาห์ 🔴
- ไม่ได้คุยเกิน 1 สัปดาห์ 🟡
- คะแนนไม่ขยับ 🟡
- Invoice ค้าง 🔴

### 8.2 Health Scoring — ระบบสุขภาพลูกค้า

ใช้กฎ **"worst signal"** — ถ้ามีสัญญาณแดง 1 อัน = ลูกค้าทั้งคนเป็นแดง

| มิติ | 🟢 ดี | 🟡 ระวัง | 🔴 วิกฤต |
|---|---|---|---|
| Deliverables | ส่งตรงเวลา | ช้า 1-2 วัน | ช้าเกิน 1 สัปดาห์ |
| Communication | คุยทุกสัปดาห์ | ไม่คุย 2 สัปดาห์ | ไม่คุย 1 เดือน |
| Implementation | >70% done | 40-70% done | <40% done |
| Invoice | จ่ายแล้ว | รอจ่าย | เกินกำหนด |
| Score Trend | คะแนนขึ้น | คงที่ | คะแนนลง |

### 8.3 Sales Pipeline — ติดตาม Prospect

```
/client-manager --pipeline
```

แสดงลูกค้าทุก stage:
```
Lead → Discovery → Proposal → Negotiation → Onboarding → Active → Renewal
```

### 8.4 รายงาน Agency รายเดือน

```
/client-manager --agency-report
```
→ สรุปภาพรวม: จำนวนลูกค้า, MRR, pipeline value, health overview

### 8.5 GEO Citation Monitoring — ติดตาม AI Citation

```
/geo-monitor
```
→ เช็คว่า AI (ChatGPT, Perplexity, Gemini) แนะนำลูกค้าหรือยัง
→ บันทึกประวัติ + แสดง trend

---

## 9. Phase 7: เรียนรู้และปรับปรุง / Learning & Improvement

### 9.1 สามรอบการเรียนรู้

| รอบ | เมื่อไหร่ | ทำอะไร |
|---|---|---|
| **Immediate** | เจอ bug ทันที | แก้ทันที + บันทึก |
| **Per-Engagement** | จบงานแต่ละลูกค้า | ทำ retrospective |
| **Quarterly** | ทุก 3 เดือน | review ระบบทั้งหมด + refactor |

### 9.2 บันทึก Bug

เจอ bug → บันทึกทันที:
```
/skill-evolution --bug
```
ระบบจะถาม: อะไรพัง? ทำไมพัง? แก้ยังไง?
→ บันทึกใน `_evolution/bugs/bug-log.md`

### 9.3 บันทึกบทเรียน

เรียนรู้อะไรใหม่ → บันทึก:
```
/skill-evolution --lesson
```
→ บันทึกใน `_evolution/lessons/lessons-index.md`

### 9.4 Retrospective — หลังจบงานลูกค้า

```
/skill-evolution --retro abc-clinic
```
ระบบจะถาม:
- อะไรทำงานได้ดี?
- อะไรที่ควรปรับปรุง?
- อะไรที่จะทำต่างถ้าทำใหม่?

→ บันทึกใน `_evolution/retrospectives/`

### 9.5 Quarterly Review — ทุก 3 เดือน

```
/skill-evolution --quarterly
```
ระบบจะ:
1. อ่าน bugs + lessons ทั้งหมด
2. วิเคราะห์ patterns
3. เสนอ code improvements
4. อัปเดต skill files
5. สร้าง changelog

**กำหนดการ:** มีนา, มิถุนา, กันยา, ธันวา

### 9.6 ค้นหา Knowledge Base

```
/skill-evolution --memory     ← ดู knowledge ทั้งหมด
/skill-evolution --search thai font   ← ค้นหาเฉพาะเรื่อง
```

---

## 10. คำสั่งด่วน / Quick Reference

### รับลูกค้าใหม่
```
/geo-onboarding                              ← GEO client intake
/market-onboarding                           ← Marketing client intake
```

### Audit
```
/geo-audit https://url.com                   ← Full GEO audit
/market audit https://url.com                ← Full Marketing audit
/geo quick https://url.com                   ← GEO snapshot 60 วินาที
/market quick https://url.com                ← Marketing snapshot 60 วินาที
```

### Audit เฉพาะด้าน (GEO)
```
/geo citability https://url.com              ← AI citation readiness
/geo crawlers https://url.com                ← AI bot access check
/geo schema https://url.com                  ← Structured data
/geo technical https://url.com               ← Technical SEO
/geo content https://url.com                 ← Content E-E-A-T
/geo brands https://url.com                  ← Brand mentions
/geo llmstxt https://url.com                 ← llms.txt check/generate
/geo platforms https://url.com               ← Platform readiness
```

### SEO + Hybrid
```
/seo-audit-detailed https://url.com             ← ตรวจ Technical + On-page SEO
/seo-geo-hybrid https://url.com                 ← ตรวจครบทั้ง Google + AI (แพ็คเกจเด่น)
/ai-seo                                         ← เชื่อม SEO กับ AI Search
/programmatic-seo                                ← สร้างหน้าเว็บจำนวนมาก
/schema-markup                                   ← ใส่ Structured Data
/site-architecture                               ← ออกแบบโครงสร้างเว็บ
```

### SEO Content + Copy
```
/content-strategy                                ← วางแผน content 3-6 เดือน
/copywriting                                     ← เขียน copy ที่ขายได้
/copy-editing                                    ← แก้ไข copy
/ad-creative                                     ← สร้างชิ้นงานโฆษณา
/social-content                                  ← ปฏิทิน social media
```

### Email + Lead Gen
```
/cold-email                                      ← email หาลูกค้าใหม่
/email-sequence                                  ← ลำดับ email nurture
/lead-magnets                                    ← ของแถมเก็บ lead
```

### CRO (เพิ่ม Conversion)
```
/page-cro https://url.com                        ← ปรับหน้าเว็บให้ convert
/signup-flow-cro                                 ← ปรับ flow สมัคร
/form-cro                                        ← ปรับฟอร์ม
/popup-cro                                       ← ปรับ popup
/onboarding-cro                                  ← ปรับ onboarding
/paywall-upgrade-cro                             ← ปรับ paywall
/ab-test-setup                                   ← ออกแบบ A/B test
```

### กลยุทธ์
```
/competitor-alternatives                         ← วิเคราะห์คู่แข่ง
/customer-research                               ← วิจัยลูกค้า
/pricing-strategy                                ← กลยุทธ์ราคา
/launch-strategy                                 ← แผนเปิดตัว
/referral-program                                ← แนะนำเพื่อน
/churn-prevention                                ← ลด churn
/analytics-tracking                              ← วัดผล GA4
```

### Execution (GEO)
```
/geo-content-writer                          ← เขียน content GEO-ready
/geo-multilang                               ← Schema ไทย+อังกฤษ
/geo-rag                                     ← Domain-aware schema
/geo-competitor https://competitor.com       ← เช็คคู่แข่ง
/geo-monitor                                 ← ติดตาม AI citation
/geo-platform-optimizer                      ← Optimize แต่ละ platform
```

### Execution (Marketing)
```
/market copy https://url.com                 ← Copywriting
/market emails                               ← Email sequences
/market social                               ← Social media calendar
/market ads                                  ← Ad creative
/market funnel https://url.com               ← Funnel analysis
/market landing https://url.com              ← Landing page CRO
/market launch                               ← Launch playbook
/market competitors                          ← Competitive intel
/market brand                                ← Brand voice
/market seo                                  ← SEO content audit
```

### Planning & Reports
```
/implementation-orchestrator --client slug    ← สร้างแผน sprint
/implementation-orchestrator --update --client slug  ← อัปเดตสถานะ
/geo-report https://url.com                  ← GEO report (Markdown)
/geo-report-pdf https://url.com              ← GEO report (PDF)
/market report https://url.com               ← Marketing report (Markdown)
/market report-pdf https://url.com           ← Marketing report (PDF)
/market proposal                             ← Client proposal
```

### บริหารลูกค้า
```
/client-manager dashboard                    ← ดูลูกค้าทั้งหมด
/client-manager --client slug                ← ดูรายละเอียดลูกค้า
/client-manager --new-engagement slug        ← เริ่ม engagement ใหม่
/client-manager --log slug                   ← บันทึกการสื่อสาร
/client-manager --pipeline                   ← Sales pipeline
/client-manager --alerts                     ← ลูกค้าที่มีปัญหา
/client-manager --agency-report              ← รายงาน agency รายเดือน
```

### เรียนรู้และปรับปรุง
```
/skill-evolution --bug                       ← บันทึก bug
/skill-evolution --lesson                    ← บันทึกบทเรียน
/skill-evolution --retro slug                ← Retrospective
/skill-evolution --quarterly                 ← Quarterly review
/skill-evolution --memory                    ← ดู knowledge base
/skill-evolution --search keyword            ← ค้นหา knowledge
```

---

## 11. สถานการณ์ตัวอย่าง / Example Scenarios

### Scenario 1: ลูกค้าใหม่ — คลินิกเสริมความงาม ต้องการ GEO + Marketing

```
วันที่ 1: Onboarding
─────────────────────
/geo-onboarding
→ ถาม: "ชื่อคลินิก?" → "Beauty Plus Clinic"
→ ถาม: "URL?" → "beautyplus.co.th"
→ ถาม: "บริการหลัก?" → "Botox, Filler, Laser"
→ ... (ถามทีละ 2-3 ข้อ)
→ สร้าง clients/beauty-plus-clinic/profile.md
→ สร้าง baseline: GEO Score 35/100

/market-onboarding
→ ถามเพิ่ม: "งบ marketing?" → "50,000/เดือน"
→ ถามเพิ่ม: "เป้าหมาย?" → "เพิ่ม leads จาก IG + Google"
→ Marketing Maturity: Level 2 (Foundation)

วันที่ 1: Audit
─────────────────────
/geo-audit https://beautyplus.co.th
→ GEO Score: 38/100
→ Critical: ไม่มี schema, บล็อก AI bots, ไม่มี llms.txt

/market audit https://beautyplus.co.th
→ Marketing Score: 45/100
→ Critical: ไม่มี CTA ชัดเจน, content ซ้ำ, ไม่มี email list

วันที่ 2: Planning
─────────────────────
/implementation-orchestrator --client beauty-plus-clinic
→ Sprint 0 (สัปดาห์ที่ 1): เพิ่ม schema, เปิด AI bots, สร้าง llms.txt
→ Sprint 1 (สัปดาห์ที่ 2-3): แก้ technical SEO, ปรับ CTA
→ Sprint 2 (สัปดาห์ที่ 4-5): เขียน content ใหม่, สร้าง email sequence
→ Sprint 3 (สัปดาห์ที่ 6-7): optimize สำหรับแต่ละ AI platform

วันที่ 2: ส่ง Report
─────────────────────
/geo-report-pdf --lang both https://beautyplus.co.th
→ สร้าง PDF สองภาษา → ส่งลูกค้าทาง email

สัปดาห์ที่ 1: Sprint 0 Quick Wins
─────────────────────
/geo schema https://beautyplus.co.th     → สร้าง MedicalBusiness schema
/geo-multilang                           → สร้าง schema ไทย+อังกฤษ
/geo llmstxt https://beautyplus.co.th    → สร้าง llms.txt
/geo crawlers https://beautyplus.co.th   → แก้ robots.txt
/implementation-orchestrator --update --client beauty-plus-clinic

สัปดาห์ที่ 2-3: Sprint 1
─────────────────────
/geo technical https://beautyplus.co.th  → แก้ technical issues
/market landing https://beautyplus.co.th → ปรับ landing page + CTA
/market copy https://beautyplus.co.th    → เขียน copy ใหม่

สัปดาห์ที่ 4: Monthly Report
─────────────────────
/geo-audit https://beautyplus.co.th      → Re-audit: Score 38 → 58 (+20!)
/geo-report-pdf --lang both              → PDF report แสดง improvement
/client-manager --log beauty-plus-clinic → บันทึกว่าส่ง report เดือนที่ 1
```

### Scenario 2: Prospect มาถามราคา — ต้องการ Quick Assessment

```
# ลูกค้าส่ง URL มา ต้องการรู้สถานะ
/geo quick https://prospect-site.com
→ ได้ GEO snapshot ใน 1 นาที
→ "คะแนน 28/100 — Critical issues 5 จุด"

# ส่ง proposal
/market proposal
→ สร้าง proposal + scope + ราคา

# บันทึกเป็น lead
/client-manager --new-engagement prospect-site
→ Stage: Lead → Discovery
```

### Scenario 3: ลูกค้าถามว่า "คะแนนนี้เชื่อถือได้ยังไง?"

```
# ชี้ให้ดูใน PDF report:
1. หน้า "How We Scored This" — แสดง PASS/FAIL พร้อมหลักฐาน
2. หน้า "Verify Yourself" — ลิงก์ 6 เครื่องมือฟรี:
   - Google Rich Results Test → ลูกค้ากดเองได้
   - PageSpeed Insights → เห็นคะแนน speed เอง
   - robots.txt → เห็นว่าบล็อก AI bots จริง
   - Schema.org Validator → เห็นว่าไม่มี schema จริง

# บอกลูกค้า:
"คุณไม่ต้องเชื่อเรา — กดลิงก์เหล่านี้ตรวจสอบเองได้เลยครับ"
```

---

## 12. FAQ / คำถามที่พบบ่อย

### Q: ต้องรัน onboarding ก่อน audit เสมอเหรอ?
**A:** ใช่ เพราะ audit ที่ไม่มี context ของลูกค้าจะให้ findings กว้างเกินไป ไม่ตรงจุด

### Q: ลูกค้ามีทั้ง GEO + Marketing ต้อง onboarding 2 รอบ?
**A:** ใช่ แต่รอบที่ 2 จะเร็วกว่าเพราะข้อมูลพื้นฐานมีแล้ว ระบบใช้โฟลเดอร์เดียวกัน

### Q: รายงานเป็นภาษาอะไร?
**A:** เลือกได้ 3 แบบ: `--lang en` (อังกฤษ), `--lang th` (ไทย), `--lang both` (สองภาษา)
ลูกค้าไทย → ใช้ `both` เป็น default

### Q: คะแนน GEO กับ Marketing คิดยังไง?
**A:** คะแนนเป็นค่าถ่วงน้ำหนักจาก 6 ด้าน (ดูตาราง weight ใน Phase 2)
ทุก finding มี evidence ประกอบ ลูกค้าตรวจสอบเองได้

### Q: ถ้าลูกค้าไม่ให้ข้อมูลบางอย่าง?
**A:** ระบบจะใส่ "PENDING" ไว้ **ห้ามเดาหรือแต่งข้อมูลเด็ดขาด** ค่อยถามลูกค้าทีหลัง

### Q: Sprint 0 Quick Wins สำคัญยังไง?
**A:** สำคัญมาก! การแสดง improvements เร็วในสัปดาห์แรกจะสร้างความเชื่อมั่นให้ลูกค้า

### Q: เจอ bug ใน skill ทำยังไง?
**A:** รัน `/skill-evolution --bug` ทันที → ระบบจะบันทึกและหาทางแก้

### Q: Quarterly review ทำอะไรบ้าง?
**A:** ระบบอ่าน bugs + lessons ทั้งหมด → หา patterns → เสนอ code improvements → อัปเดต skills อัตโนมัติ
กำหนดการ: มี.ค., มิ.ย., ก.ย., ธ.ค.

### Q: ข้อมูลลูกค้าเก็บที่ไหน?
**A:** `~/.claude/skills/clients/[slug]/` — มี profile, audit results, implementation plan, communication log ทั้งหมด
**อย่า commit ข้อมูลลูกค้าขึ้น git** (.gitignore ป้องกันไว้แล้ว)

### Q: ใช้ได้บน Windows ไหม?
**A:** PDF reports อาจมีปัญหา Thai font เพราะ Sathu + Krungthep เป็น macOS-only
ต้องติดตั้ง Noto Sans Thai เป็น fallback: `pip install fonts-noto-sans-thai`

---

## 13. Appendix A: คำอธิบาย Marketing Skills / Marketing Skills Reference

### ภาพรวม

ระบบ Marketing ประกอบด้วย **16 skills** แบ่งเป็น 4 กลุ่ม:

| กลุ่ม | Skills | หน้าที่ |
|---|---|---|
| **Orchestrator** | `/market` | ศูนย์กลางสั่งงาน — route คำสั่งไปยัง skill ย่อย |
| **วิเคราะห์ (Analysis)** | audit, copy, funnel, landing, competitors, brand, seo | ตรวจสอบสถานะ + หาจุดปรับปรุง |
| **สร้างเนื้อหา (Generation)** | emails, social, ads, launch | สร้าง deliverables พร้อมใช้งาน |
| **บริหาร (Operations)** | onboarding, report, report-pdf, proposal | รับลูกค้า + ส่งรายงาน + ปิดงาน |

---

### 13.1 `/market` — Main Orchestrator (ศูนย์กลางสั่งงาน)

**หน้าที่:** เป็นตัวกลางรับคำสั่ง แล้ว route ไปยัง skill เฉพาะทางที่ถูกต้อง ไม่ต้องจำชื่อ skill ย่อยทั้งหมด — พิมพ์ `/market` ตามด้วย subcommand ได้เลย

**Subcommands ทั้งหมด:**
```
/market audit <url>        → market-audit
/market quick <url>        → quick marketing snapshot
/market copy <url>         → market-copy
/market emails             → market-emails
/market social             → market-social
/market ads <url>          → market-ads
/market funnel <url>       → market-funnel
/market landing <url>      → market-landing
/market launch             → market-launch
/market competitors <url>  → market-competitors
/market brand <url>        → market-brand
/market seo <url>          → market-seo
/market report <url>       → market-report
/market report-pdf <url>   → market-report-pdf
/market proposal           → market-proposal
```

---

### 13.2 `/market-onboarding` — Client Intake (รับลูกค้าใหม่)

**หน้าที่:** เก็บข้อมูลลูกค้า Marketing รายใหม่ผ่านการถามทีละ 2-3 คำถาม ประเมิน Marketing Maturity Level (1-5) และสร้างโฟลเดอร์ + baseline report อัตโนมัติ

**ข้อมูลที่เก็บ:**
- Business model (B2B/B2C), ช่องทาง marketing ปัจจุบัน
- งบประมาณ, เป้าหมาย (Leads/Sales/Awareness)
- Social media presence, เว็บไซต์, คู่แข่ง

**ผลลัพธ์:**
- `clients/[slug]/profile.md` — ข้อมูลลูกค้า
- `clients/[slug]/baseline-audit.md` — คะแนนเริ่มต้น
- Marketing Maturity Level + quick-win recommendations

**ใช้เมื่อ:** ลูกค้าใหม่ทุกราย — **ต้องรันก่อน audit เสมอ**

---

### 13.3 `/market audit` — Full Marketing Audit (ตรวจสอบเต็มรูปแบบ)

**หน้าที่:** รัน 5 subagents พร้อมกันเพื่อวิเคราะห์เว็บไซต์แบบครอบคลุม ตรวจจับประเภทธุรกิจอัตโนมัติ (SaaS, e-commerce, agency, local, creator, marketplace) แล้วปรับเกณฑ์ให้ตรง

**5 Subagents:**
| Subagent | ตรวจอะไร |
|---|---|
| Content & Messaging | คุณภาพ copy, value proposition, brand voice |
| Conversion | CTA, landing page UX, conversion path |
| SEO | Keywords, backlinks, on-page optimization |
| Competitive | คู่แข่ง, positioning, market share |
| Brand & Trust | Social proof, testimonials, ความน่าเชื่อถือ |

**ผลลัพธ์:** `MARKETING-AUDIT.md` — รายงานวิเคราะห์พร้อม Marketing Score 0-100

**ใช้เมื่อ:** ต้องการวิเคราะห์สถานะ marketing ทั้งหมดของลูกค้า

---

### 13.4 `/market copy` — Copywriting Analysis & Generation (วิเคราะห์ + เขียน copy)

**หน้าที่:** ดึง copy จากเว็บไซต์ (headlines, body, CTAs, social proof) มาวิเคราะห์ ให้คะแนน แล้วเขียน copy ใหม่ที่ดีกว่าพร้อม before/after เปรียบเทียบ

**สิ่งที่วิเคราะห์:**
- Headlines — ชัด, ดึงดูด, มี benefit หรือไม่
- Body copy — อ่านง่าย, เน้นลูกค้า, มี framework (PAS/AIDA)
- CTAs — ชัดเจน, urgent, ตำแหน่งเหมาะสม
- Social proof — testimonials, ตัวเลข, logos

**ผลลัพธ์:** `COPY-SUGGESTIONS.md` — copy เดิม vs copy ใหม่ + เหตุผลที่เปลี่ยน

**ใช้เมื่อ:** copy ในเว็บอ่อน, conversion rate ต่ำ, ต้องการ copy ใหม่

---

### 13.5 `/market emails` — Email Sequence Generation (สร้าง email sequence)

**หน้าที่:** สร้าง email sequences พร้อมส่ง — subject lines, body copy, timing, และ segmentation strategy ครบถ้วน

**ประเภท sequence ที่สร้างได้:**
- **Welcome** — ต้อนรับสมาชิกใหม่
- **Nurture** — สร้างความสัมพันธ์ + educate
- **Launch** — เปิดตัวสินค้า/บริการ
- **Re-engagement** — ดึงลูกค้าเก่ากลับ
- **Cart abandonment** — ตาม convert ผู้ที่ทิ้ง cart

**ผลลัพธ์:** `EMAIL-SEQUENCES.md` — email ทุกฉบับพร้อม subject line, body, timing, หมายเหตุ segmentation

**ใช้เมื่อ:** ต้องการสร้าง email marketing ใหม่หรือปรับปรุง sequence เดิม

---

### 13.6 `/market social` — Social Media Calendar (ปฏิทินโซเชียล 30 วัน)

**หน้าที่:** วิเคราะห์ brand + audience แล้วสร้างปฏิทิน social media 30 วัน พร้อม posts, hooks, hashtags สำหรับแต่ละ platform

**สิ่งที่ได้:**
- แนะนำ platform ที่เหมาะกับธุรกิจ
- Content pillars (3-5 หัวข้อหลัก)
- Posts พร้อมใช้งาน — caption, hooks, hashtags
- Repurposing strategy — 1 content ใช้ได้หลาย platform

**ผลลัพธ์:** `SOCIAL-CALENDAR.md` — ปฏิทิน 30 วัน + content strategy + posts พร้อมโพสต์

**ใช้เมื่อ:** ต้องการวางแผน social media หรือไม่รู้จะโพสต์อะไร

---

### 13.7 `/market ads` — Ad Creative & Copy (สร้างแคมเปญโฆษณา)

**หน้าที่:** วิเคราะห์สินค้า/บริการ กลุ่มเป้าหมาย USP แล้วสร้างแคมเปญโฆษณาครบ — copy, targeting, งบประมาณ สำหรับหลาย platform

**Platforms ที่รองรับ:**
- Google Ads (Search + Display)
- Meta (Facebook + Instagram)
- LINE Ads / TikTok Ads (ถ้าเหมาะ)

**สิ่งที่ได้ต่อ campaign:**
- Ad copy หลาย variations (A/B testing)
- Audience targeting recommendations
- Budget allocation + bidding strategy
- Creative specs + brief

**ผลลัพธ์:** `AD-CAMPAIGNS.md` — แคมเปญพร้อมรัน + copy + targeting + budget

**ใช้เมื่อ:** ต้องการสร้างหรือปรับปรุงแคมเปญโฆษณา

---

### 13.8 `/market funnel` — Sales Funnel Analysis (วิเคราะห์ funnel)

**หน้าที่:** trace ทุกขั้นตอนจาก visitor → customer แล้วหาจุดที่คนหลุด (drop-off) พร้อมแนะวิธีแก้ + ประมาณ revenue impact

**ตรวจจับ funnel type อัตโนมัติ:**
- Lead generation | SaaS trial/demo | E-commerce
- Webinar | Application | Community | Content

**สิ่งที่วิเคราะห์ทุกขั้น:**
- Friction points — อะไรทำให้คนหยุด
- Clarity — เข้าใจง่ายไหม ต้องทำอะไรต่อ
- Trust signals — มีหลักฐานความน่าเชื่อถือไหม
- Conversion rate benchmarks — เทียบกับค่าเฉลี่ยอุตสาหกรรม

**ผลลัพธ์:** `FUNNEL-ANALYSIS.md` — แผนผัง funnel + จุด drop-off + แผนแก้ไขจัดลำดับ

**ใช้เมื่อ:** conversion rate ต่ำ, ไม่รู้ว่าคนหลุดตรงไหน

---

### 13.9 `/market landing` — Landing Page CRO (วิเคราะห์ landing page)

**หน้าที่:** วิเคราะห์ landing page แบบ section-by-section ให้คะแนน 1-10 ทุก section พร้อมแนะ fixes จัดลำดับความสำคัญ

**7-Point CRO Framework:**
1. Hero section (headline + value prop)
2. Social proof (testimonials, logos, numbers)
3. Benefits/features presentation
4. Objection handling
5. CTA design + placement
6. Trust & credibility signals
7. Page speed + mobile experience

**ตรวจจับ page type:** Lead capture, SaaS signup, E-commerce, Webinar, App download, Waitlist, Consultation

**ผลลัพธ์:** `LANDING-CRO.md` — คะแนนแต่ละ section + conversion benchmarks + fixes จัดลำดับ

**ใช้เมื่อ:** landing page convert ต่ำ, ต้องการ CRO ก่อนรัน ads

---

### 13.10 `/market launch` — Launch Playbook (แผนเปิดตัวสินค้า)

**หน้าที่:** สร้างแผนเปิดตัวสินค้า/บริการแบบ week-by-week พร้อม templates, checklists, email sequences, social posts ทุกอย่างที่ต้องใช้

**Timeline ที่สร้าง:**
- **Pre-launch** (2-4 สัปดาห์ก่อน): สร้าง hype, collect waitlist
- **Launch week**: เปิดตัว, push ทุกช่องทาง
- **Post-launch** (1-2 สัปดาห์หลัง): follow-up, optimize, collect feedback

**สิ่งที่ได้:**
- Checklist ทุกสัปดาห์
- Email sequences (teaser → launch → follow-up)
- Social posts พร้อมใช้
- Metrics dashboard template

**ผลลัพธ์:** `LAUNCH-PLAYBOOK.md` — playbook สมบูรณ์พร้อม execute

**ใช้เมื่อ:** เปิดตัวสินค้า/บริการ/feature ใหม่

---

### 13.11 `/market competitors` — Competitive Intelligence (วิเคราะห์คู่แข่ง)

**หน้าที่:** หาคู่แข่ง 3 ระดับ (direct, indirect, aspirational) วิเคราะห์กลยุทธ์ marketing ของแต่ละราย แล้วหา gaps + โอกาสที่ลูกค้ายังไม่ได้ทำ

**สิ่งที่วิเคราะห์ต่อคู่แข่ง:**
- Positioning & messaging — พูดกับใคร, ยังไง
- Channels — ใช้ช่องทางไหนบ้าง, เน้นอะไร
- Content strategy — โพสต์อะไร, ถี่แค่ไหน
- Pricing & offers — ราคา, promotions
- Strengths & weaknesses — จุดแข็ง/จุดอ่อน

**ผลลัพธ์:** `COMPETITOR-REPORT.md` — comparison table + positioning gaps + steal-worthy tactics

**ใช้เมื่อ:** ต้องการรู้ว่าคู่แข่งทำอะไร, หาจุดต่างสำหรับ positioning

---

### 13.12 `/market brand` — Brand Voice Analysis (วิเคราะห์เสียงแบรนด์)

**หน้าที่:** วิเคราะห์ว่าแบรนด์สื่อสารอย่างไรข้ามทุกช่องทาง (เว็บ, social, email, blog) แล้วสร้าง brand voice guidelines สำหรับใช้งานจริง

**สิ่งที่วิเคราะห์:**
- Tone — formal/casual, serious/playful, technical/simple
- Voice — personality ของแบรนด์
- Language patterns — คำที่ใช้บ่อย, ความยาวประโยค
- Consistency — สม่ำเสมอข้ามช่องทางไหม

**ผลลัพธ์:** `BRAND-VOICE.md` — brand voice guidelines + do's & don'ts + ตัวอย่าง tone แต่ละสถานการณ์

**ใช้เมื่อ:** ต้องการให้ทีมเขียน content สม่ำเสมอ, จ้าง copywriter ใหม่

---

### 13.13 `/market seo` — SEO Content Audit (ตรวจ SEO)

**หน้าที่:** ตรวจ SEO แบบผสม — รัน script อัตโนมัติ + manual expert review ครอบคลุม on-page SEO, E-E-A-T, keywords, technical SEO, และ content strategy

**สิ่งที่ตรวจ:**
- **On-page:** title, meta description, headings (H1-H6), internal links, images + alt text
- **E-E-A-T:** ประสบการณ์, ความเชี่ยวชาญ, ความน่าเชื่อถือ
- **Keywords:** target keywords, keyword gaps, search intent matching
- **Technical:** schema/structured data, page speed, mobile-friendly
- **Content strategy:** content gaps, topic clusters, link building opportunities

**ผลลัพธ์:** `SEO-AUDIT.md` — findings + recommendations จัดลำดับ

**ใช้เมื่อ:** ต้องการปรับปรุง organic search ranking

---

### 13.14 `/market report` — Marketing Report (รายงาน Markdown)

**หน้าที่:** รวบรวมผลจาก skills ทั้งหมดที่รันไปแล้ว (audit, CRO, SEO, brand, competitors ฯลฯ) เข้าเป็นรายงาน Markdown ฉบับเดียว พร้อม scores + findings + action plan

**สิ่งที่ได้:**
- Executive summary
- คะแนนรวม + คะแนนแยกรายด้าน
- Key findings จัดลำดับ (Critical → High → Medium → Low)
- Action plan พร้อม revenue impact estimates
- ถ้ายังไม่เคยรัน skill ใด → จะรัน quick audit ให้อัตโนมัติ

**ผลลัพธ์:** `MARKETING-REPORT.md` — รายงานสำหรับใช้ภายใน

**ใช้เมื่อ:** ต้องการสรุปผลงานรวม, ใช้ภายในทีม

---

### 13.15 `/market report-pdf` — PDF Report (รายงาน PDF)

**หน้าที่:** สร้างรายงาน PDF ที่สวยงาม มี visual elements — score gauges, bar charts, comparison tables, color-coded findings — สำหรับส่งลูกค้า

**หน้ารายงาน:**
- หน้าปก + Marketing Score gauge
- Score breakdown (bar chart 6 categories)
- Key findings + severity color-coding
- Action plan จัดลำดับ
- Competitive landscape (ถ้ามีข้อมูล)
- Methodology

**ผลลัพธ์:** `MARKETING-REPORT.pdf` — PDF พร้อมส่งลูกค้า

**ใช้เมื่อ:** ส่งรายงานให้ลูกค้า, ต้องการ presentation-ready format

---

### 13.16 `/market proposal` — Client Proposal (สร้าง proposal)

**หน้าที่:** สร้าง proposal มืออาชีพ — positioning, scope of work, pricing options, ROI projections — พร้อมส่งลูกค้าเพื่อปิดงาน

**สิ่งที่ได้:**
- Executive summary — สรุปปัญหา + โอกาส
- Proposed services — scope ละเอียด
- Pricing options — 2-3 packages (Good/Better/Best)
- Timeline — แผนงานคร่าวๆ
- ROI projections — ประมาณผลตอบแทน
- Terms & conditions

**ผลลัพธ์:** `CLIENT-PROPOSAL.md` — proposal พร้อมส่ง

**ใช้เมื่อ:** ต้องการปิดงานลูกค้าใหม่, ส่ง proposal ตอบ RFP

---

### สรุป: เลือกใช้ Skill ไหนดี?

| สถานการณ์ | Skill ที่แนะนำ |
|---|---|
| ลูกค้าใหม่มาถาม "ช่วยดูเว็บหน่อย" | `/market quick <url>` → ดูภาพรวม 60 วิ |
| รับลูกค้าใหม่เข้าระบบ | `/market-onboarding` → เก็บข้อมูล + baseline |
| ต้องการวิเคราะห์เต็ม | `/market audit <url>` → audit ครบทุกด้าน |
| Copy ในเว็บอ่อน ไม่ convert | `/market copy <url>` → เขียน copy ใหม่ |
| ต้องการ email marketing | `/market emails` → สร้าง sequence พร้อมส่ง |
| ไม่รู้จะโพสต์อะไร | `/market social` → ปฏิทิน 30 วัน |
| จะรัน ads แต่ไม่รู้จะเขียนอะไร | `/market ads <url>` → แคมเปญพร้อมรัน |
| Conversion rate ต่ำ | `/market funnel <url>` → หาจุด drop-off |
| Landing page ไม่ convert | `/market landing <url>` → CRO analysis |
| เปิดตัวสินค้าใหม่ | `/market launch` → playbook ทุกสัปดาห์ |
| อยากรู้ว่าคู่แข่งทำอะไร | `/market competitors <url>` → competitive intel |
| ทีม content เขียนไม่สม่ำเสมอ | `/market brand <url>` → brand voice guide |
| SEO ต้องปรับปรุง | `/market seo <url>` → SEO audit + fixes |
| ส่งรายงานลูกค้า | `/market report-pdf <url>` → PDF สวยงาม |
| ปิดงานลูกค้าใหม่ | `/market proposal` → proposal + pricing |

---

## Appendix B: โครงสร้างโฟลเดอร์ / Folder Structure

```
~/.claude/skills/
├── geo/                        ← GEO orchestrator + scripts
│   ├── SKILL.md
│   ├── scripts/
│   │   ├── generate_pdf_report.py  ← GEO PDF generator
│   │   ├── thai_fonts.py           ← Thai font utility
│   │   ├── citability_scorer.py
│   │   ├── brand_scanner.py
│   │   ├── fetch_page.py
│   │   └── llmstxt_generator.py
│   └── schema/                     ← JSON-LD templates
│       ├── organization.json
│       ├── local-business.json
│       ├── article-author.json
│       ├── product-ecommerce.json
│       ├── software-saas.json
│       └── website-searchaction.json
│
├── geo-audit/                  ← Full GEO audit
├── geo-onboarding/             ← Client intake
├── geo-citability/             ← AI citation scoring
├── geo-crawlers/               ← AI bot access
├── geo-schema/                 ← Structured data
├── geo-technical/              ← Technical SEO
├── geo-content/                ← Content E-E-A-T
├── geo-brand-mentions/         ← Brand authority
├── geo-llmstxt/                ← llms.txt
├── geo-platform-optimizer/     ← Per-platform optimization
├── geo-competitor/             ← Competitor analysis
├── geo-content-writer/         ← Content generation
├── geo-monitor/                ← Citation monitoring
├── geo-multilang/              ← Thai+English bilingual
├── geo-rag/                    ← Domain knowledge routing
├── geo-report/                 ← Markdown report
├── geo-report-pdf/             ← PDF report
│
├── market/                     ← Marketing orchestrator + scripts
│   ├── SKILL.md
│   ├── scripts/
│   │   ├── generate_pdf_report.py  ← Marketing PDF generator
│   │   ├── analyze_page.py
│   │   ├── competitor_scanner.py
│   │   └── social_calendar.py
│   └── templates/                  ← Email + content templates
│       ├── email-welcome.md
│       ├── email-nurture.md
│       ├── email-launch.md
│       ├── content-calendar.md
│       ├── launch-checklist.md
│       └── proposal-template.md
│
├── market-audit/               ← Full marketing audit
├── market-onboarding/          ← Client intake
├── market-ads/                 ← Ad creative
├── market-brand/               ← Brand voice
├── market-competitors/         ← Competitive intel
├── market-copy/                ← Copywriting
├── market-emails/              ← Email sequences
├── market-funnel/              ← Funnel analysis
├── market-landing/             ← Landing page CRO
├── market-launch/              ← Launch playbook
├── market-proposal/            ← Client proposals
├── market-report/              ← Markdown report
├── market-report-pdf/          ← PDF report
├── market-seo/                 ← SEO content
├── market-social/              ← Social media
│
├── client-manager/             ← Agency CRM
├── implementation-orchestrator/← Sprint planning
├── skill-evolution/            ← Learning system
│
├── _evolution/                 ← Knowledge base
│   ├── memory.md               ← Master index
│   ├── changelog.md            ← System changes
│   ├── bugs/
│   │   └── bug-log.md
│   ├── lessons/
│   │   └── lessons-index.md
│   └── patterns/
│       ├── what-works.md
│       ├── anti-patterns.md
│       └── client-preferences.md
│
└── clients/                    ← Client data (gitignored)
    └── [slug]/
        ├── profile.md
        ├── baseline-audit.md
        ├── implementation-plan.md
        ├── sprint-log.md
        ├── engagement.md
        ├── comms-log.md
        ├── citation-history.json
        └── assets/
```

---

**สร้างโดย:** GEO + Marketing Agency Suite v2.0
**จำนวน Skills:** 96 (18 GEO + 17 Marketing + 35 SEO/Marketing จาก Corey Haines + 1 Hybrid + 7 Operations)
**อัปเดตล่าสุด:** เมษายน 2026
**พัฒนาด้วย:** Claude Code + Claude Opus
