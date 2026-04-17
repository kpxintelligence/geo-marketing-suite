# GEO Skills Guide — คู่มืออธิบาย 18 Skills แบบละเอียด

> **สำหรับ:** ทีมงาน GEO Agency, Owner, และผู้ที่ต้องการเข้าใจว่า Skill แต่ละตัวทำอะไร
> **อัพเดท:** มีนาคม 2026

---

## สารบัญ

1. ภาพรวม — 5 หมวด 18 Skills
2. หมวด Core — ประตูหลัก
3. หมวด Audit — วิเคราะห์เว็บไซต์
4. หมวด Content — สร้างและประเมินเนื้อหา
5. หมวด Intelligence — ข้อมูลเชิงกลยุทธ์
6. หมวด Workflow — ขั้นตอนและ Output
7. ตารางสรุปรวม
8. ลำดับการใช้งาน (เมื่อรับลูกค้าใหม่)

---

# ส่วนที่ 1: ภาพรวม — 5 หมวด 18 Skills

| หมวด | จำนวน Skill | จุดประสงค์หลัก |
|------|------------|---------------|
| Core | 1 | ประตูหลักที่รวมทุกอย่าง |
| Audit | 4 | วิเคราะห์สถานะปัจจุบันของเว็บไซต์ |
| Content | 4 | ประเมินและสร้างเนื้อหา |
| Intelligence | 4 | ข้อมูลเชิงกลยุทธ์จากภายนอก |
| Workflow | 5 | ขั้นตอนและ Output ที่ส่งลูกค้า |

---

# ส่วนที่ 2: CORE — ประตูหลัก

## SKILL 1: /geo — Swiss Army Knife

**Command:** /geo [subcommand] [url]

### มันคืออะไร?
Skill หลักที่รวมทุกความสามารถไว้ในที่เดียว เหมือน "hub" ที่เชื่อม subcommand ทั้งหมด

### Subcommands ที่มี:
| Command | ทำอะไร |
|---------|--------|
| /geo audit <url> | Full audit ทั้งเว็บ (เรียก subagent ขนาน) |
| /geo page <url> | วิเคราะห์หน้าเดียวแบบลึก |
| /geo citability <url> | คะแนน AI citation readiness |
| /geo crawlers <url> | ตรวจ AI crawler access |
| /geo llmstxt <url> | วิเคราะห์/สร้าง llms.txt |
| /geo brands <url> | scan brand mentions |
| /geo platforms <url> | optimize per AI platform |
| /geo schema <url> | structured data audit + generate |
| /geo technical <url> | technical SEO audit |
| /geo content <url> | E-E-A-T content assessment |
| /geo report <url> | สร้าง text report สำหรับลูกค้า |
| /geo report-pdf <url> | สร้าง PDF report พร้อมกราฟ |
| /geo quick <url> | snapshot 60 วินาที |

### Input / Output:
- Input: URL ของเว็บไซต์ลูกค้า
- Output: ขึ้นอยู่กับ subcommand

### ใช้เมื่อ:
- เริ่มต้นการทำงานกับลูกค้าใหม่
- ต้องการ quick overview โดยไม่ต้องจำ skill ชื่ออื่น

---

# ส่วนที่ 3: AUDIT — วิเคราะห์เว็บไซต์

## SKILL 2: /geo-audit — Full GEO Audit (Orchestrator)

### มันคืออะไร?
Skill ที่ทรงพลังที่สุดสำหรับการ Audit ใช้ parallel subagent delegation ส่ง agent หลายตัวทำงานพร้อมกัน ผลลัพธ์คือ GEO Score รวม (0-100) พร้อม Action Plan

### ทำงานอย่างไร:
ส่งงานออกเป็น 5 subagent ทำพร้อมกัน:
- Agent 1: AI Citability Analysis
- Agent 2: Platform Readiness Check
- Agent 3: Technical Infrastructure
- Agent 4: Content Quality (E-E-A-T)
- Agent 5: Schema & Structured Data

จากนั้นรวมผลทั้ง 5 เป็น GEO Composite Score และสร้าง Prioritized Action Plan

### Input / Output:
- Input: URL หรือ domain ของลูกค้า
- Output: GEO Score (0-100), รายงาน 5 ด้าน, Action Plan ลำดับความสำคัญ

### ใช้เมื่อ:
- เริ่ม project ใหม่กับลูกค้า (Week 1, Day 2)
- ต้องการ baseline ก่อนเริ่ม optimize

---

## SKILL 3: /geo-technical — Technical SEO Audit

### มันคืออะไร?
ตรวจสอบสุขภาพทางเทคนิคของเว็บไซต์ใน 8 หมวดหมู่ โดยเน้นปัญหาที่กระทบ AI crawler โดยเฉพาะ

### 8 หมวดที่ตรวจ:
| หมวด | ทำไมสำคัญสำหรับ GEO |
|------|---------------------|
| Server-Side Rendering (SSR) | AI crawlers ไม่ execute JavaScript |
| robots.txt | อาจบล็อก AI crawlers โดยไม่ตั้งใจ |
| Core Web Vitals | Google ใช้ Speed เป็น ranking signal |
| HTTPS / Security | AI platforms ไม่อ้างอิงเว็บไม่ปลอดภัย |
| Mobile Optimization | 60%+ traffic มาจาก mobile |
| Indexability | เว็บต้อง crawlable ก่อนจะถูก cite |
| URL Structure | Clean URL = easier entity recognition |
| Structured Data Presence | สัญญาณพื้นฐาน AI entity recognition |

### Input / Output:
- Input: URL ของเว็บไซต์
- Output: Technical Health Report, รายการปัญหาเรียงลำดับความเร่งด่วน

### ใช้เมื่อ:
- Week 1, Day 2 ของ project ใหม่
- ลูกค้าบ่นว่าไม่ติดผล search แม้มี content ดี

### Critical Finding ที่พบบ่อย:
73% ของเว็บไซต์ไทย ใช้ JavaScript-only rendering ทำให้ AI crawlers ไม่เห็นเนื้อหาใด ๆ เลย

---

## SKILL 4: /geo-crawlers — AI Crawler Access Analysis

### มันคืออะไร?
ตรวจสอบว่า AI crawlers แต่ละตัวสามารถเข้าถึงเว็บไซต์ได้หรือไม่ ผ่านการอ่าน robots.txt, meta tags, และ HTTP headers

### AI Crawlers ที่ตรวจ:
| Crawler | เป็นของ | ผลลัพธ์ถ้าบล็อก |
|---------|---------|----------------|
| GPTBot | OpenAI (ChatGPT) | ไม่ถูก cite ใน ChatGPT |
| Google-Extended | Google (AI Overviews) | ไม่ติด AI Overview |
| PerplexityBot | Perplexity | ไม่ถูก cite ใน Perplexity |
| ClaudeBot | Anthropic | ไม่ถูก cite ใน Claude |
| Gemini | Google Gemini | ไม่ถูก cite ใน Gemini |
| Bingbot | Microsoft Copilot | ไม่ถูก cite ใน Copilot |

### Input / Output:
- Input: URL -> อ่าน /robots.txt, HTTP headers
- Output: Access Map (Allowed / Blocked / Unknown) + แนะนำ robots.txt ที่แก้แล้ว

### ใช้เมื่อ:
- ลูกค้าถามว่า "ทำไม ChatGPT ไม่กล่าวถึงเรา?"
- หลัง technical audit

### สถิติสำคัญ:
43% ของเว็บไซต์ บล็อก GPTBot โดยไม่ตั้งใจ ผ่าน wildcard rules ใน robots.txt

---

## SKILL 5: /geo-citability — AI Citability Scoring

### มันคืออะไร?
วิเคราะห์เนื้อหาหน้าเว็บแล้วให้คะแนน 0-100 ว่า AI มีโอกาสจะ cite/quote เนื้อหานั้นแค่ไหน พร้อมบอกว่าต้องแก้อะไรเพื่อเพิ่มคะแนน

### ปัจจัยที่ใช้คำนวณคะแนน:
| ปัจจัย | น้ำหนัก |
|--------|---------|
| Answer Density | สูง |
| Quote Extractability | สูง |
| Fact Richness | กลาง |
| Authority Signals | กลาง |
| Structure (heading, list, table) | กลาง |
| Unique Insights | สูง |

### เกณฑ์คะแนน:
- 0-40 = ต่ำ — AI ไม่น่าจะ cite
- 41-60 = ปานกลาง — cite ได้บ้างในบางคำถาม
- 61-80 = ดี — cite ได้สม่ำเสมอ
- 81-100 = ดีมาก — cite บ่อยในคำถาม relevant

### Input / Output:
- Input: URL ของหน้าที่ต้องการประเมิน
- Output: Citability Score + รายการ passage ที่ควรเขียนใหม่ + ตัวอย่างที่แก้แล้ว

### สถิติ:
Passage ที่ AI extract ได้ดีที่สุดมีความยาว 134-167 คำ (ยาวพอมีบริบท สั้นพอตัดมา cite ได้)

---

# ส่วนที่ 4: CONTENT — สร้างและประเมินเนื้อหา

## SKILL 6: /geo-content — Content Quality & E-E-A-T Assessment

### มันคืออะไร?
ประเมินคุณภาพเนื้อหาผ่าน Framework E-E-A-T ของ Google ซึ่งตอนนี้ AI search ทุกแพลตฟอร์มใช้เป็น signal หลักในการตัดสินว่าจะ cite เนื้อหาจากที่ใด

### E-E-A-T คืออะไร?
- E = Experience: มีประสบการณ์จริงหรือเปล่า?
- E = Expertise: มีความเชี่ยวชาญในเรื่องนั้นไหม?
- A = Authoritativeness: เป็นที่ยอมรับในวงการไหม?
- T = Trustworthiness: น่าเชื่อถือแค่ไหน?

### ตัวอย่างเนื้อหาที่ดีและไม่ดี:
| มิติ | ตัวอย่างที่ดี | ตัวอย่างที่แย่ |
|------|-------------|--------------|
| Experience | "จากประสบการณ์รักษาผู้ป่วย 1,200+ ราย" | "ตามที่ผู้เชี่ยวชาญกล่าว" |
| Expertise | ระบุ credentials, ปริญญา, ใบอนุญาต | ไม่มีข้อมูลผู้เขียน |
| Authority | มีคนอ้างถึง, featured ใน media | ไม่มีใครรู้จัก |
| Trust | มี source, วันที่ update ชัดเจน | ไม่มีวันที่, ไม่มี source |

### Input / Output:
- Input: URL หรือ content text
- Output: E-E-A-T Score แต่ละมิติ, รายการ gap, แนะนำวิธีแก้ไข

---

## SKILL 7: /geo-content-writer — Domain-Aware GEO Content Generator

### มันคืออะไร?
เขียน content ที่ออกแบบมาให้ AI อยากจะ cite โดยเฉพาะ รู้จักศัพท์เฉพาะในแต่ละ domain และใส่ Schema markup อัตโนมัติ

### Content Types ที่สร้างได้:
| ประเภท | ตัวอย่าง |
|--------|---------|
| FAQ Article | "คลินิกความงาม ต่างจาก โรงพยาบาลอย่างไร?" |
| How-to Guide | "วิธีเลือก Wellness Program สำหรับผู้บริหาร" |
| Comparison Article | "Botox vs Filler: อะไรเหมาะกับคุณ?" |
| Listicle | "5 เหตุผลที่โรงแรมสัตว์เลี้ยงควรมี Vet on-site" |
| Expert Interview | "นพ.สมชาย อธิบาย..." |

### 4 Domains ที่รองรับ:
- Medical_Wellness: ศัพท์แพทย์, กฎ อย. ไทย, ยศวิชาชีพ
- Pet_Care_Hotels: มาตรฐาน สพ.ส., breed-specific care
- Premium_Dining: ศัพท์ culinary, Michelin criteria
- Real_Estate_Longevity: กฎกรรมสิทธิ์ไทย, ศัพท์สุขภาพระยะยาว

### Input / Output:
- Input: Domain, หัวข้อ, ประเภท content, ภาษา (Thai/EN)
- Output: Article พร้อม Schema JSON-LD + Citability analysis

### ใช้เมื่อ:
- Week 2, Day 1-2 ของ project
- สร้าง content batch รายเดือน (8 ชิ้น/เดือน)

---

## SKILL 8: /geo-schema — Schema.org Structured Data

### มันคืออะไร?
ตรวจ, validate, และสร้าง JSON-LD Schema markup ที่ช่วยให้ AI เข้าใจว่าเว็บไซต์นี้เป็น entity อะไร ทำอะไร และเชื่อมโยงกับอะไร

### ทำไม Schema สำคัญสำหรับ GEO?
- Traditional SEO: Schema -> Google Rich Results -> CTR สูงขึ้น
- GEO: Schema -> AI Entity Graph -> AI รู้ว่า entity คือใคร -> AI cite ได้ถูกต้อง

### Schema Types ที่สร้าง:
| Type | ใช้สำหรับ |
|------|---------|
| Organization | ทุก business |
| LocalBusiness | ธุรกิจที่มีหน้าร้าน |
| MedicalOrganization | คลินิก, โรงพยาบาล |
| Physician | แพทย์เฉพาะทาง |
| FAQPage | หน้า FAQ |
| HowTo | บทความขั้นตอน |
| Article | บทความทั่วไป |
| Product / Service | สินค้าและบริการ |

### Input / Output:
- Input: URL ของเว็บไซต์, ประเภทธุรกิจ
- Output: JSON-LD พร้อมใส่ใน head, validation report, missing schema list

---

## SKILL 9: /geo-llmstxt — llms.txt Generator

### มันคืออะไร?
สร้างและวิเคราะห์ไฟล์ llms.txt มาตรฐานใหม่ที่ Jeremy Howard เสนอใน September 2024 เพื่อให้เว็บไซต์บอก AI systems ว่าเว็บมีอะไรบ้างและอยากให้ AI ใช้ข้อมูลอะไร

### llms.txt คืออะไร?
เหมือน robots.txt แต่สำหรับ AI:
- robots.txt: บอก crawlers ว่าอ่านได้/ไม่ได้ที่ไหน
- llms.txt: บอก AI ว่าเว็บคืออะไร มีเนื้อหาอะไร ควรอ้างอิงอย่างไร

### Input / Output:
- Input: URL ของเว็บไซต์ หรือข้อมูล business
- Output: ไฟล์ llms.txt พร้อม deploy + validation + recommendations

### สถิติ:
เว็บไซต์ที่มี llms.txt มีคะแนน AI citation สูงกว่าเว็บที่ไม่มีถึง 34% (Q1 2025)

---

# ส่วนที่ 5: INTELLIGENCE — ข้อมูลเชิงกลยุทธ์

## SKILL 10: /geo-competitor — Competitor Intelligence

### มันคืออะไร?
ค้นหาคู่แข่งในตลาดเดียวกัน, ดึง schema markup, และเปรียบเทียบ GEO signals เพื่อหา Gap ที่ลูกค้าแพ้คู่แข่ง

### กระบวนการ:
1. Input: URL ลูกค้า หรือ ประเภทธุรกิจ
2. ค้นหาคู่แข่ง Top 5-10 ในตลาดไทย
3. ดึง schema, llms.txt, AI crawler access ของแต่ละคู่แข่ง
4. เปรียบเทียบ GEO signals ทุกมิติ
5. สร้าง Gap Analysis

### Input / Output:
- Input: URL ลูกค้า + ระบุ market/niche
- Output: Competitor List, GEO Comparison Table, Gap Analysis, Quick Wins

### ใช้เมื่อ:
- Week 2, Day 3 ของ project
- ประชุม sales pitch ให้ลูกค้า

---

## SKILL 11: /geo-brand-mentions — Brand Authority Scanner

### มันคืออะไร?
ตรวจสอบว่าแบรนด์ลูกค้าถูกกล่าวถึงใน platforms ที่ AI ใช้เป็น source หรือไม่

### Platforms ที่ตรวจ:
| Platform | ทำไมสำคัญ |
|---------|----------|
| Wikipedia | Knowledge base หลักของ AI models |
| Wikidata | Entity graph ที่ AI ใช้เชื่อมโยง entity |
| Google Business Profile | Local search + Google AI |
| YouTube | Video content ที่ AI อ้างถึง |
| LinkedIn Company | Professional authority signal |
| Industry Directories | Niche authority |
| News Media | Third-party validation สูง |
| Review Sites | Trust signal + UGC |

### Brand Authority Score:
- 0-30: แทบไม่มีตัวตนบน AI ต้องสร้าง presence ด่วน
- 31-60: มีบ้าง แต่ยังขาด platforms สำคัญ
- 61-80: แข็งแกร่งพอสมควร optimize ส่วนที่ขาด
- 81-100: Strong brand entity AI cite ได้ง่าย

### สถิติสำคัญ:
Brand mentions มีความสัมพันธ์กับ AI citation 3 เท่า แข็งแกร่งกว่า backlinks (Ahrefs, December 2025)

---

## SKILL 12: /geo-monitor — Citation Monitoring

### มันคืออะไร?
ส่ง query จำลองไปยัง AI search platforms แล้ว track ว่าแบรนด์ลูกค้าถูก cite หรือไม่ ในคำถามที่ relevant กับธุรกิจ

### Metrics ที่ track:
| Metric | คำอธิบาย |
|--------|---------|
| Citation Rate | % ของ queries ที่ถูก cite |
| Citation Rank | อยู่ลำดับที่เท่าไหร่ในคำตอบ |
| Platform Coverage | cite ใน ChatGPT? Perplexity? Gemini? |
| Competitor Citation | คู่แข่งถูก cite แทนบ่อยแค่ไหน? |

### Input / Output:
- Input: ชื่อแบรนด์, URL, keyword targets
- Output: Monthly Citation Report, Trend data, Gap Analysis

### ใช้เมื่อ:
- สัปดาห์ที่ 1 ของทุกเดือน (monitoring routine)
- หลัง publish content ใหม่

---

## SKILL 13: /geo-platform-optimizer — Platform-Specific Optimizer

### มันคืออะไร?
Optimize เว็บไซต์ให้เหมาะกับ AI search platform แต่ละตัวโดยเฉพาะ เพราะแต่ละแพลตฟอร์มมีวิธีเลือก source และ logic การ cite ที่แตกต่างกัน

### Key Stat:
มีแค่ 11% ของ domains เท่านั้นที่ถูก cite โดยทั้ง ChatGPT และ Google AI Overviews สำหรับ query เดียวกัน

### แต่ละ Platform ชอบอะไร:
| Platform | เน้น |
|---------|------|
| Google AI Overviews | Authority + Freshness |
| ChatGPT | Comprehensive answers |
| Perplexity | Real-time accuracy |
| Gemini | Multimodal + Google ecosystem |
| Bing Copilot | Microsoft ecosystem |

### Input / Output:
- Input: URL + ระบุว่าต้องการ optimize สำหรับ platform ไหน
- Output: Platform-specific recommendations แยกตาม 5 platforms

---

# ส่วนที่ 6: WORKFLOW — ขั้นตอนและ Output

## SKILL 14: /geo-onboarding — Client Intake Agent

### มันคืออะไร?
Agent ที่ทำหน้าที่เก็บข้อมูลลูกค้าใหม่ผ่าน structured conversation, validate ข้อมูล, detect domain, สร้าง folder structure, และ generate GEO baseline report

### ขั้นตอนที่ทำอัตโนมัติ:
Step 1: เก็บข้อมูลพื้นฐาน (ชื่อธุรกิจ, URL, ประเภทธุรกิจ)
Step 2: Auto-detect domain (Medical / Pet / Dining / Real Estate)
Step 3: สร้าง Folder Structure ตามมาตรฐาน
Step 4: Quick GEO Baseline (ตรวจ robots.txt, Schema, llms.txt)
Step 5: สร้าง Quick Win List (ทำได้ใน Week 1)

### Input / Output:
- Input: ชื่อธุรกิจ + URL (แค่นี้พอ — agent จะถามเพิ่มเอง)
- Output: intake-form.md, folder structure, baseline report, quick win list

### ใช้เมื่อ:
วันแรกที่รับลูกค้าใหม่ เสมอ — นี่คือ step แรกก่อนทุก skill อื่น

---

## SKILL 15: /geo-rag — Multi-Domain RAG Knowledge Router

### มันคืออะไร?
โหลด Domain-Specific Knowledge ก่อนที่ skill อื่นจะสร้าง schema หรือ content เพื่อให้ได้ศัพท์เฉพาะ, กฎระเบียบ, และมาตรฐานที่ถูกต้องตาม domain

### RAG = Retrieval-Augmented Generation
- แบบปกติ (ไม่มี RAG): Prompt -> AI -> Schema ทั่วไป (ศัพท์อาจผิด)
- แบบมี RAG: Prompt + Domain Knowledge -> AI -> Schema ถูกต้อง domain

### 4 Domain Knowledge Bases:
| Domain | ความรู้ที่โหลด |
|--------|-------------|
| Medical_Wellness | กฎ อย. ไทย, ยศแพทย์ (นพ./พญ./ศ.นพ.), ราชวิทยาลัย, มาตรฐาน JCI/HA |
| Pet_Care_Hotels | กฎ สพ.ส., breed-specific needs, veterinary terms |
| Premium_Dining | ศัพท์ culinary (mise en place, tasting menu), Michelin criteria |
| Real_Estate_Longevity | กฎกรรมสิทธิ์คนต่างชาติไทย, Longevity standards |

### ใช้เมื่อ:
- ก่อน /geo-schema เสมอ
- ก่อน /geo-content-writer เสมอ
- ใช้เป็น preprocessing step

---

## SKILL 16: /geo-multilang — Bilingual Thai + English GEO

### มันคืออะไร?
สร้าง Schema markup และ content สองภาษา (Thai + English) ในครั้งเดียว ทำให้ AI ทั้งไทยและต่างประเทศสามารถ cite ได้ถูกต้อง

### ทำไม Bilingual สำคัญ?
ถ้ามีแค่ภาษาเดียว เสีย 50% ของ audience:
- คนไทยถาม "คลินิกความงามที่ดีในกรุงเทพ?" -> AI ต้องหาข้อมูลภาษาไทย
- ชาวต่างชาติถาม "Best medical clinic in Bangkok?" -> AI ต้องหาข้อมูลภาษาอังกฤษ

### Thai-Specific Additions:
- Thai regulatory bodies: แพทยสภา, ราชวิทยาลัย, อย.
- Thai social platforms: LINE Official, TikTok ไทย
- Thai payment methods: PromptPay, Thai bank transfer

### Input / Output:
- Input: Business info + Domain
- Output: Bilingual Schema JSON-LD + Thai FAQ + English FAQ

### ใช้เมื่อ:
- Package C ที่ target ทั้งตลาดไทยและนานาชาติ
- Medical tourism
- Real estate ที่ขายให้ต่างชาติ

---

## SKILL 17: /geo-report — Client Report Generator (Text)

### มันคืออะไร?
รวบรวมผลจาก audit skills ทั้งหมดแล้วสร้างรายงานภาษาธุรกิจสำหรับส่งลูกค้า เขียนสำหรับ business owner อ่าน ไม่ใช่ developer

### โครงสร้างรายงาน:
1. Executive Summary (1 หน้า)
   - GEO Score รวม
   - เดือนนี้ดีขึ้น/แย่ลงแค่ไหน?
   - สิ่งสำคัญที่สุดที่ต้องทำ

2. Metrics Dashboard
   - Citation Rate, Brand Authority Score, Citability Score, Technical Health

3. What We Did This Month

4. What AI Says About You (ตัวอย่าง citations)

5. Next Month Plan

6. Appendix: Technical Details

### Input / Output:
- Input: ผลจาก audit skills ที่ทำไปแล้ว
- Output: Markdown report พร้อมส่งลูกค้า

### ใช้เมื่อ:
- สัปดาห์สุดท้ายของทุกเดือน
- ก่อน client review meeting

---

## SKILL 18: /geo-report-pdf — PDF Report Generator

### มันคืออะไร?
แปลง GEO audit data เป็น PDF สวยงาม พร้อมกราฟ, gauge charts, และ color-coded tables ready ส่งลูกค้าได้เลย

### สิ่งที่มีใน PDF:
| Section | รายละเอียด |
|---------|-----------|
| Cover Page | Logo, ชื่อลูกค้า, วันที่ |
| Score Gauges | Gauge chart แสดง GEO Score |
| Platform Readiness | Bar chart แต่ละ AI platform |
| Technical Health | Color-coded checklist |
| Citability Analysis | Top passages ที่ควรแก้ไข |
| Action Plan | Priority table (High/Medium/Low) |
| Month-over-Month | Trend เปรียบเทียบ |

### เทคโนโลยีที่ใช้:
Python + ReportLab -> PDF พร้อม Thai font support (Arial Unicode)

### Input / Output:
- Input: ผลจาก /geo-report หรือ audit data JSON
- Output: PDF ไฟล์พร้อมส่งลูกค้า (ปกติ 8-15 หน้า)

### ใช้เมื่อ:
- ทุกสิ้นเดือน ส่งพร้อม invoice
- Milestone report (เดือนที่ 3, 6, 12)
- Sales pitch ให้ลูกค้าใหม่

---

# ส่วนที่ 7: ตารางสรุปรวม

| ลำดับ | Skill | Command | หมวด | ใช้เมื่อ | Output หลัก |
|-------|-------|---------|------|---------|------------|
| 1 | GEO Master | /geo | Core | ทุกสถานการณ์ | ขึ้นกับ subcommand |
| 2 | Full Audit | /geo-audit | Audit | เริ่ม project | GEO Score + Action Plan |
| 3 | Technical | /geo-technical | Audit | ตรวจ infra | Technical Health Report |
| 4 | Crawlers | /geo-crawlers | Audit | ตรวจ bot access | Access Map + fix |
| 5 | Citability | /geo-citability | Audit | ประเมิน content | Score 0-100 |
| 6 | Content Audit | /geo-content | Content | E-E-A-T check | E-E-A-T scores |
| 7 | Content Writer | /geo-content-writer | Content | สร้าง content | Article + Schema |
| 8 | Schema | /geo-schema | Content | structured data | JSON-LD markup |
| 9 | llms.txt | /geo-llmstxt | Content | AI guide file | llms.txt |
| 10 | Competitor | /geo-competitor | Intelligence | Gap analysis | Comparison report |
| 11 | Brand Mentions | /geo-brand-mentions | Intelligence | Brand presence | Authority Score |
| 12 | Monitor | /geo-monitor | Intelligence | Track citations | Monthly report |
| 13 | Platform | /geo-platform-optimizer | Intelligence | Platform-specific | 5 platform recs |
| 14 | Onboarding | /geo-onboarding | Workflow | ลูกค้าใหม่ | Intake + folders |
| 15 | RAG | /geo-rag | Workflow | ก่อน schema/content | Domain knowledge |
| 16 | Multilang | /geo-multilang | Workflow | Thai+EN markets | Bilingual output |
| 17 | Report | /geo-report | Workflow | สิ้นเดือน | Text report |
| 18 | Report PDF | /geo-report-pdf | Workflow | ส่งลูกค้า | PDF พร้อมส่ง |

---

# ส่วนที่ 8: ลำดับการใช้งาน — เมื่อรับลูกค้าใหม่

WEEK 1 (Foundation)

Day 1: Client Setup
  - /geo-onboarding: เก็บข้อมูล + สร้าง folder structure

Day 2: Full Audit
  - /geo-audit: GEO Score baseline (parallel subagents)
  - /geo-technical: Technical health check
  - /geo-crawlers: ตรวจ AI crawler access

Day 3-4: Quick Wins
  - /geo-rag: โหลด domain knowledge
  - /geo-schema: สร้าง Schema JSON-LD
  - /geo-llmstxt: สร้าง llms.txt
  - /geo-brand-mentions: ตรวจ brand presence

Day 5: Citability Baseline
  - /geo-citability: คะแนน content ที่มีอยู่
  - /geo-content: E-E-A-T assessment

WEEK 2 (Content + Intelligence)

Day 1-2: Content Creation
  - /geo-rag: โหลด domain knowledge
  - /geo-content-writer: สร้าง FAQ + How-to articles (4 ชิ้น)

Day 3: Competitor Analysis
  - /geo-competitor: Gap analysis vs คู่แข่ง

Day 4: Platform Optimization (Package C เท่านั้น)
  - /geo-platform-optimizer: 5 platform recommendations
  - /geo-multilang: Bilingual content + schema

Day 5: First Report
  - /geo-report: สร้าง text report
  - /geo-report-pdf: Export PDF ส่งลูกค้า

MONTHLY ROUTINE (สัปดาห์ที่ 4 ของทุกเดือน)

  - /geo-monitor: ตรวจ citation status
  - /geo-content-writer: content batch ใหม่ (4-8 ชิ้น)
  - /geo-competitor: update competitor check
  - /geo-report + /geo-report-pdf: ส่งลูกค้า

---

สร้างโดย GEO Agency | Claude Code Skill System | อัพเดท มีนาคม 2026
