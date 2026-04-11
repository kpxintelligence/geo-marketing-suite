---
name: proposal-gen
description: สร้าง Proposal สำหรับ pitch ลูกค้า GEO Agency — tailored ตาม vertical พร้อมราคา timeline deliverables ใช้เมื่อผู้ใช้พิมพ์: proposal, สร้าง proposal, pitch, เสนอราคา, ใบเสนอราคา, เสนองาน
---


# /proposal-gen — GEO Proposal Generator


## Goal
สร้าง Proposal ที่ tailored ตาม vertical ของลูกค้า ภายใน 5 นาที แทนที่จะเขียนใหม่ทุกครั้ง — ใช้ข้อมูลจาก client profile + template ตาม industry


## Commands
```
/proposal-gen [ชื่อลูกค้า]                    → สร้าง proposal จาก client profile
/proposal-gen [ชื่อลูกค้า] --package starter  → Package Starter 15,000 บาท
/proposal-gen [ชื่อลูกค้า] --package growth   → Package Growth 35,000 บาท/เดือน
/proposal-gen [ชื่อลูกค้า] --package full     → Full Agency 80,000+ บาท
/proposal-gen [ชื่อลูกค้า] --lang th          → ภาษาไทยเท่านั้น
/proposal-gen new [URL]                        → สร้างโดยไม่มี profile (quick)
```


## Context Files
- อ่าน `company.md` สำหรับราคาและ packages
- อ่าน `clients/[ชื่อ]/profile.md` สำหรับข้อมูลลูกค้า
- อ่าน `clients/[ชื่อ]/GEO-AUDIT-REPORT.md` ถ้ามี (ใส่คะแนนจริง)


## [ชื่อลูกค้า]
### วันที่: [วันที่] | Valid: 30 วัน

---


## ทำไม [ชื่อลูกค้า] ต้องทำ GEO ตอนนี้?

[Pain Points 3 ข้อที่ตรงกับ vertical]

**สถานการณ์ปัจจุบัน:**
- GEO Score: [XX]/100 (ถ้ามี audit แล้ว)
- Schema Markup: [มี/ไม่มี]
- AI Crawler Access: [Allow/Block]

---


## ราคา

| รายการ | ราคา |
|--------|------|
| [Package] | [ราคา] บาท |
| **รวม** | **[ราคา] บาท** |

*ราคาไม่รวม VAT 7% | ชำระ 50% เพื่อเริ่มงาน*

---


## Next Step

[ ] อนุมัติ Proposal นี้
[ ] นัดประชุม Kickoff (30 นาที)
[ ] ชำระ 50% เพื่อเริ่มงาน

ติดต่อ: [email] | [Line]
```

### Step 4: ตรวจสอบ + บันทึก
```
4.1 ตรวจราคาตรงกับ company.md
4.2 ตรวจ timeline realistic ไม่โอ้อวด
4.3 ตรวจ pain points ตรงกับ vertical
4.4 บันทึก: clients/[ชื่อ]/PROPOSAL-[วันที่].md
```


## Pricing Reference (จาก company.md)
| Package | ราคา | ระยะเวลา |
|---------|------|---------|
| GEO Starter | 15,000-25,000 บาท | 1-3 วัน |
| GEO Growth | 35,000 บาท/เดือน | รายเดือน (min 3 เดือน) |
| Schema Setup | 10,000 บาท | ครั้งเดียว |
| Content Package | 30,000+ บาท | 10 บทความ/เดือน |
| Full Agency | 80,000+ บาท | 6 เดือนขึ้นไป |


## Output
1. **PROPOSAL-[วันที่].md** บันทึกใน client folder
2. **Summary ในแชท** — ราคา, timeline, next step


---

## Reference Documents

Load these on demand using the Read tool:

- **Negotiation Rules**: `Read references/negotiation-rules.md`
- **Quality Rules**: `Read references/quality-rules.md`

---

## Templates

Load these on demand using the Read tool:

- **Steps**: `Read templates/steps.md`
- **สิ่งที่เราจะทำให้**: `Read templates/section.md`
