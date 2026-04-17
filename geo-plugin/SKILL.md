# Skill: /geo-plugin — GEO Optimization Plugin (ครบวงจร)
> Plugin หลักสำหรับ Claude Cowork | หมวด: Core GEO
> รวม: Audit + Schema + Content + llms.txt + Report ในไฟล์เดียว

---

## Goal (เป้าหมาย)

ทำ Generative Engine Optimization (GEO) ให้ลูกค้าครบวงจร
ตั้งแต่วิเคราะห์สถานะปัจจุบัน → หาจุดอ่อน → สร้าง structured data →
เพิ่ม citability → จนถึงส่งรายงานพร้อมใช้

---

## Commands (คำสั่ง)

```
/geo-plugin [URL]                     → Full GEO process (Standard mode)
/geo-plugin [URL] --quick             → Snapshot 60 วินาที
/geo-plugin [URL] --full              → Full + PDF + llms.txt + Schema files
/geo-plugin [URL] --audit-only        → เฉพาะ audit ไม่สร้าง assets
/geo-plugin [URL] --schema-only       → เฉพาะ generate Schema markup
/geo-plugin [URL] --content-only      → เฉพาะ Content + FAQ recommendations
/geo-plugin [URL] --vertical clinic   → เพิ่ม context คลินิกความงาม
/geo-plugin [URL] --vertical hospital → เพิ่ม context โรงพยาบาล
/geo-plugin [URL] --vertical hotel    → เพิ่ม context โรงแรม
/geo-plugin [URL] --vertical realestate → เพิ่ม context คอนโด/อสังหาฯ
/geo-plugin [URL] --lang th           → Thai-only (ไม่ทำ bilingual)
/geo-plugin [URL] --lang both         → Thai + English (default สำหรับ Medical)
/geo-plugin [URL] --save [ชื่อลูกค้า] → บันทึกผลลงใน client folder
```

---

## Mode Overview

| Mode | เวลา | ผลลัพธ์ | ใช้เมื่อ |
|------|------|--------|---------|
| `--quick` | 60 วินาที | GEO Score draft + 3 Quick Wins | Pitch/Cold Email |
| Standard | 30-60 นาที | Full report + Schema + Content plan | Project เริ่มต้น |
| `--full` | 1-3 ชั่วโมง | ทุกอย่าง + PDF + llms.txt + Schema files | Package ครบชุด |

---

## Steps: STANDARD MODE

### Phase 1: ข้อมูลพื้นฐาน

```
1.1 ถามถ้าไม่มี:
    - ชื่อธุรกิจ (ภาษาไทย + อังกฤษ)
    - Vertical: clinic / hospital / hotel / realestate / wellness
    - กลุ่มเป้าหมาย: ไทย / ต่างชาติ / ทั้งคู่
    - บริการหลัก 3-5 อย่าง

1.2 Fetch หน้าแรก [URL] ด้วย browser/fetch
    - ดึง HTML source
    - ตรวจ <title>, <meta description>, <h1>
    - ตรวจ JSON-LD ที่มีอยู่แล้ว

1.3 Fetch [URL]/robots.txt
    → บันทึก: AI crawlers ตัวไหนถูก allow/block

1.4 Fetch [URL]/llms.txt
    → บันทึก: มีหรือไม่มี
```

### Phase 2: วิเคราะห์ 5 ด้านพร้อมกัน (Parallel)

```
ส่ง 5 tasks วิเคราะห์พร้อมกัน:

[A] CITABILITY ANALYSIS
    - อ่าน content หน้าแรก + หน้าบริการหลัก
    - ประเมิน: Answer Density, Quote Extractability, Fact Richness
    - ให้ Citability Score: 0-100
    - ระบุ 3 passage ที่ควรเขียนใหม่

[B] TECHNICAL AUDIT
    - ตรวจ: HTTPS, robots.txt, meta tags
    - ตรวจ: AI Crawler Access (GPTBot, ClaudeBot, PerplexityBot, Google-Extended)
    - ประเมิน: มี SSR หรือ JS-only?
    - ให้ Technical Score: 0-100

[C] SCHEMA & STRUCTURED DATA
    - ตรวจ JSON-LD ที่มีอยู่
    - ระบุ: Schema type ที่ควรมีตาม vertical
    - ให้ Schema Score: 0-100
    - สร้าง: JSON-LD ที่ขาดอยู่

[D] CONTENT & E-E-A-T
    - ประเมิน: Experience, Expertise, Authoritativeness, Trustworthiness
    - ตรวจ: มีชื่อผู้เขียน + credentials ไหม?
    - ตรวจ: FAQ section มีไหม?
    - ให้ Content Score: 0-100

[E] AI PLATFORM READINESS
    - ตรวจ: Google AI Overviews readiness
    - ตรวจ: Perplexity citation potential
    - ตรวจ: ChatGPT knowledge readiness
    - ให้ Platform Score: 0-100
```

### Phase 3: คำนวณ GEO Composite Score

```
GEO Score = ค่าเฉลี่ยถ่วงน้ำหนัก:
- Citability:  30% (สำคัญที่สุด)
- Schema:      25%
- Technical:   20%
- Content:     15%
- Platform:    10%

เกณฑ์:
- 0-40  = Critical — ต้องแก้ด่วน
- 41-60 = Poor — มีงานทำมาก
- 61-75 = Fair — กำลังพัฒนา
- 76-85 = Good — เห็นผลได้แล้ว
- 86-100 = Excellent — AI cite สม่ำเสมอ
```

### Phase 4: สร้าง Deliverables

#### 4A: GEO Audit Report (internal)

```markdown
# GEO AUDIT REPORT — [ชื่อลูกค้า]
วันที่: [วันที่] | Version: 1.0

## GEO Score รวม: [XX]/100 — [ระดับ]

| ด้าน | คะแนน | ระดับ | ปัญหาหลัก |
|------|-------|-------|-----------|
| Citability | XX/100 | | |
| Schema | XX/100 | | |
| Technical | XX/100 | | |
| Content | XX/100 | | |
| Platform | XX/100 | | |

## AI Crawler Access
| Crawler | สถานะ | ผล |
|---------|-------|-----|
| GPTBot (ChatGPT) | Allow / Block | |
| ClaudeBot (Claude) | | |
| PerplexityBot | | |
| Google-Extended | | |
| Bingbot (Copilot) | | |

## Schema Markup ที่มีอยู่
[รายการ]

## Schema ที่ขาด (ต้องสร้าง)
[รายการ]

## Action Plan — เรียงตาม ROI
### Priority HIGH (ทำก่อน — ผลชัดเร็ว)
1. [action] | Effort: ต่ำ | Impact: สูง | เวลา: X วัน
2. [action]
3. [action]

### Priority MEDIUM (ทำใน 30 วัน)
...

### Priority LOW (ทำใน 90 วัน)
...
```

#### 4B: Schema JSON-LD Files (ตาม Vertical)

**สำหรับคลินิกความงาม:**
```json
{
  "@context": "https://schema.org",
  "@type": "MedicalClinic",
  "name": "[ชื่อคลินิก]",
  "alternateName": "[ชื่อภาษาอังกฤษ]",
  "description": "[คำอธิบาย 150-200 คำ]",
  "url": "[URL]",
  "telephone": "[เบอร์โทร]",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[ที่อยู่]",
    "addressLocality": "[เมือง]",
    "addressCountry": "TH"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "[lat]",
    "longitude": "[long]"
  },
  "openingHours": "[Mo-Sa 09:00-18:00]",
  "medicalSpecialty": "Dermatology",
  "availableService": [
    {
      "@type": "MedicalTherapy",
      "name": "[บริการ 1]"
    }
  ],
  "hasMap": "[Google Maps URL]",
  "sameAs": ["[Facebook URL]", "[Instagram URL]"],
  "knowsAbout": ["[หัวข้อที่เชี่ยวชาญ]"]
}
```

**สำหรับโรงพยาบาล:**
```json
{
  "@context": "https://schema.org",
  "@type": "Hospital",
  "name": "[ชื่อ รพ.]",
  "description": "[คำอธิบาย]",
  "url": "[URL]",
  "accreditation": "JCI / HA",
  "medicalSpecialty": ["[สาขา 1]", "[สาขา 2]"],
  "availableService": [],
  "hasMap": "[URL]",
  "department": [
    {
      "@type": "MedicalClinic",
      "name": "[ชื่อแผนก]",
      "medicalSpecialty": "[สาขา]"
    }
  ]
}
```

**สำหรับโรงแรม:**
```json
{
  "@context": "https://schema.org",
  "@type": "Hotel",
  "name": "[ชื่อโรงแรม]",
  "description": "[คำอธิบาย]",
  "url": "[URL]",
  "starRating": { "@type": "Rating", "ratingValue": "5" },
  "amenityFeature": [
    { "@type": "LocationFeatureSpecification", "name": "Swimming Pool", "value": true },
    { "@type": "LocationFeatureSpecification", "name": "Spa", "value": true }
  ],
  "priceRange": "฿฿฿",
  "checkinTime": "14:00",
  "checkoutTime": "12:00"
}
```

**สำหรับคอนโด / อสังหาฯ:**
```json
{
  "@context": "https://schema.org",
  "@type": "Apartment",
  "name": "[ชื่อโครงการ]",
  "description": "[คำอธิบาย]",
  "numberOfRooms": "[จำนวน]",
  "floorSize": { "@type": "QuantitativeValue", "value": "[ตร.ม.]", "unitCode": "MTK" },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "[lat]",
    "longitude": "[long]"
  },
  "containsPlace": {
    "@type": "Place",
    "name": "BTS [สถานีใกล้สุด]",
    "description": "ห่าง [X] เมตร"
  }
}
```

#### 4C: FAQ Schema (ทุก vertical)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "[คำถามที่ AI ถามบ่อย 1]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[คำตอบ 134-167 คำ — ความยาวที่ AI ชอบ cite]"
      }
    },
    {
      "@type": "Question",
      "name": "[คำถาม 2]",
      "acceptedAnswer": { "@type": "Answer", "text": "[คำตอบ]" }
    }
  ]
}
```

#### 4D: llms.txt Template

```markdown
# [ชื่อธุรกิจ]

> [คำอธิบาย 1-2 ประโยค — บอกว่าธุรกิจนี้คืออะไร]

## About
[ชื่อธุรกิจ] คือ [ประเภทธุรกิจ] ตั้งอยู่ที่ [ที่ตั้ง]
[บริการหลัก]: [รายการ]
[จุดเด่น]: [USP]

## Services
- [บริการ 1]: [URL หน้านั้น]
- [บริการ 2]: [URL]

## Expertise
[หัวข้อที่เชี่ยวชาญ — ให้ AI รู้ว่าจะถามเรื่องอะไรได้บ้าง]

## Contact
- Location: [ที่อยู่]
- Phone: [เบอร์]
- Hours: [เวลาทำการ]

## Key Pages
- Homepage: [URL]
- Services: [URL]
- About/Team: [URL]
- FAQ: [URL]
- Contact: [URL]

## Languages
Thai (Primary), English (Secondary)

## AI Permissions
This site welcomes AI crawlers for indexing and citation purposes.
Allowed: GPTBot, ClaudeBot, PerplexityBot, Google-Extended
```

#### 4E: Content Recommendations

```markdown
## 5 หัวข้อ Content ที่ AI จะ Cite ได้ทันที

ตาม vertical [ชื่อ vertical]:

1. **[หัวข้อ FAQ]**
   - คำถามที่คน + AI ถามบ่อย: "[คำถาม]?"
   - Schema: FAQPage
   - Target length: 600-800 คำ
   - Answer First: ตอบใน paragraph แรกภายใน 2 ประโยค

2. **[หัวข้อ How-to]**
   - ...

3. **[หัวข้อ Comparison]**
   - ...

4. **[หัวข้อ Expert Opinion]**
   - ต้องระบุ: ชื่อผู้เชี่ยวชาญ + credentials
   - ...

5. **[หัวข้อ Local Guide]**
   - ...
```

#### 4F: Client Report (ส่งลูกค้า)

```markdown
# รายงาน GEO — [ชื่อธุรกิจ]
**จัดทำโดย:** [ชื่อ Agency] | **วันที่:** [วันที่]

---

## GEO Score ของคุณ: [XX]/100

[progress bar visual: ████████░░ XX%]

**สถานะ:** [ระดับ — ข้อความอธิบายที่เข้าใจง่าย ไม่ใช้ jargon]

---

## เราพบอะไรบ้าง?

### สิ่งดีที่คุณมีอยู่แล้ว
✓ [จุดแข็ง 1]
✓ [จุดแข็ง 2]

### สิ่งที่ทำให้ AI ยังไม่แนะนำคุณ
✗ [ปัญหา 1 — อธิบายให้เข้าใจโดยไม่ต้องรู้ technical]
✗ [ปัญหา 2]
✗ [ปัญหา 3]

---

## สิ่งที่เราจะทำให้ใน 30 วัน

| สัปดาห์ | งาน | ผลที่คาดหวัง |
|---------|-----|------------|
| 1 | แก้ robots.txt + เพิ่ม Schema | AI crawlers เข้าถึงได้ |
| 2 | สร้าง FAQ content 3 หัวข้อ | AI มีข้อมูลให้ cite |
| 3 | สร้าง llms.txt | AI รู้จักธุรกิจคุณครบถ้วน |
| 4 | Monitor + รายงานผล | เห็น citations แรก |

---

## Next Step

**[Package ที่แนะนำ]: [ราคา]**

[ปุ่ม/ลิงก์] → นัดประชุม 30 นาที เพื่อดูผล Audit ด้วยกัน
```

### Phase 5: Quality Check & Save

```
5.1 ตรวจว่า GEO Score สอดคล้องกับ findings
5.2 ตรวจว่า Schema JSON-LD ถูก syntax
5.3 ตรวจว่า llms.txt ไม่มีข้อมูลผิด
5.4 ถ้าใช้ --save [ชื่อ] → บันทึกลง clients/[ชื่อ]/
5.5 แจ้ง user: "พร้อมส่งลูกค้าหรือต้องการแก้ไขอะไรก่อน?"
```

---

## Steps: QUICK MODE (--quick)

```
1. Fetch homepage → ดึง title, description, h1
2. Fetch robots.txt → เช็ค GPTBot allow/block
3. ตรวจ JSON-LD ใน homepage
4. ประเมิน Citability Score คร่าวๆ (ไม่ต้อง 5 subagents)
5. Output ใน 60 วินาที:
   - Estimated GEO Score: XX/100
   - Top 3 ปัญหาที่เห็นชัด
   - 3 Quick Wins (ทำได้ภายใน 3 วัน)
   - Pitch line สำหรับ cold email
```

---

## Steps: FULL MODE (--full)

```
ทำทุกอย่างใน Standard Mode บวกเพิ่ม:

F1. สร้าง Schema files แยกไฟล์:
    - schema-[businesstype].json
    - schema-faqpage.json
    - schema-breadcrumb.json
    - schema-webpage.json
    - schema-all-combined.html (พร้อม embed)

F2. สร้าง llms.txt พร้อมใช้

F3. สร้าง Content Briefs 5 หัวข้อ (พร้อมเขียน)

F4. Competitor Quick Scan (ดูคู่แข่ง 2-3 ราย)

F5. เรียก /geo-report-pdf → สร้าง PDF

F6. บันทึกทุกไฟล์ใน clients/[ชื่อ]/
```

---

## Output Format Summary

| Output | Quick | Standard | Full |
|--------|-------|----------|------|
| GEO Score (5 ด้าน) | estimate | ✓ | ✓ |
| AI Crawler Map | บาง bot | ✓ ทุก bot | ✓ |
| Schema JSON-LD | - | inline | แยกไฟล์ |
| llms.txt | - | draft | ✓ พร้อมใช้ |
| Content Recommendations | 3 หัวข้อ | 5 หัวข้อ | 5 + Briefs |
| Client Report | - | ✓ .md | ✓ .md + .pdf |
| Action Plan | 3 Quick Wins | 30 วัน | 90 วัน |
| Competitor Analysis | - | - | ✓ |
| บันทึกใน client folder | - | ถ้าใช้ --save | ✓ อัตโนมัติ |

---

## Vertical-Specific Rules

### คลินิกความงาม
- Schema หลัก: MedicalClinic, MedicalTherapy, Physician
- ห้าม: claim ว่า "รักษาหายขาด", รูป before/after ต้องมี disclaimer
- ต้องมี: ชื่อแพทย์ + ใบอนุญาตประกอบวิชาชีพ
- FAQ ที่ AI ถามบ่อย: "โบท็อกซ์อยู่ได้กี่เดือน?", "ฉีดฟิลเลอร์เจ็บไหม?"

### โรงพยาบาล
- Schema หลัก: Hospital, Physician, MedicalSpecialty, MedicalProcedure
- ต้องมี: JCI/HA accreditation ใน Schema
- Bilingual default: ไทย + อังกฤษ (Medical Tourism)
- FAQ: "ค่ารักษาพยาบาลเท่าไหร่?", "รับประกันสุขภาพได้ไหม?"

### โรงแรม
- Schema หลัก: Hotel, LodgingBusiness, AmenityFeature
- ต้องมี: starRating, priceRange, checkinTime/checkoutTime
- FAQ: "Check-in เวลาไหน?", "มีที่จอดรถไหม?", "รับสัตว์เลี้ยงไหม?"
- Local Guide content: สำคัญมากสำหรับ AI travel recommendations

### คอนโด / อสังหาฯ
- Schema หลัก: Apartment, RealEstateListing, GeoCoordinates
- ต้องมี: ระยะห่างจาก BTS/MRT ใน schema
- ห้าม: guarantee capital gain หรือ ROI
- FAQ: "ราคาเริ่มต้นเท่าไหร่?", "ผ่อนเดือนละเท่าไหร่?"

---

## Error Handling

```
ถ้า URL ไม่สามารถ fetch ได้:
→ บอก user และขอ HTML source หรือ screenshot

ถ้า robots.txt ไม่มี:
→ บันทึกว่า "ไม่มี robots.txt — AI crawlers เข้าได้ทั้งหมด"
→ แนะนำให้สร้าง robots.txt ที่ explicit allow

ถ้าไม่รู้ vertical:
→ ถามก่อนดำเนินการต่อ (อย่า assume)

ถ้า Schema มีอยู่แล้วบางส่วน:
→ ระบุว่าอันไหนดีแล้ว อันไหนต้องเพิ่ม/แก้
→ ไม่ overwrite ทั้งหมด แค่ merge สิ่งที่ขาด
```

---

## Notes

- เสมอเริ่มด้วย GEO Score ก่อน — ตัวเลขช่วย set expectations
- ถ้าคะแนนต่ำมาก (< 40) → เน้น "โอกาส" ไม่ใช่ "ปัญหา" เพื่อ close deal
- Schema ที่สร้างต้อง validate ด้วย schema.org validator ก่อนส่งลูกค้า
- llms.txt ต้องไม่มีข้อมูลที่เป็น false advertising
- Client Report ต้องอ่านเข้าใจโดยคน non-technical ใน 3 นาที
