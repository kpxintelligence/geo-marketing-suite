---
name: new-client
description: รับลูกค้าใหม่ GEO Agency — เก็บข้อมูลครบถ้วน สร้าง client folder, profile, baseline assessment ใน session เดียว ใช้เมื่อผู้ใช้พิมพ์: ลูกค้าใหม่, new client, รับงานใหม่, onboarding, เก็บข้อมูลลูกค้า
---


# /new-client — Client Onboarding


## Goal
เก็บข้อมูลลูกค้าใหม่แบบครบถ้วน สร้าง folder structure, client profile และ baseline assessment ใน session เดียว — ไม่ต้องถามซ้ำในครั้งถัดไป


## Commands
```
/new-client                     → เริ่ม onboarding ใหม่ (ถามคำถามทีละข้อ)
/new-client [ชื่อ] [URL]        → เริ่มพร้อมข้อมูลเบื้องต้น
/new-client resume [ชื่อ]       → ดึง profile ที่มีอยู่แล้วมาต่อ
```


## Steps

### Step 1: เก็บข้อมูลพื้นฐาน (ถามทีละข้อ อย่าถามทีเดียวหมด)

```
1.1  ชื่อธุรกิจ / แบรนด์ (ภาษาไทยและอังกฤษ)
1.2  URL เว็บไซต์หลัก
1.3  อุตสาหกรรม (คลินิก / รพ. / โรงแรม / คอนโด / wellness / อื่นๆ)
1.4  ที่ตั้ง (จังหวัด หรือย่าน)
1.5  บริการหลัก 3-5 อย่าง
1.6  กลุ่มเป้าหมาย (คนไทย / expat / นักท่องเที่ยวต่างชาติ / ทุกกลุ่ม)
1.7  Package ที่สนใจ (Starter 15K / Growth 35K / Full 80K+)
1.8  Budget ประมาณ (ถ้าบอกได้)
1.9  ปัญหาหลักที่อยากแก้ (ถามแบบ open-ended)
1.10 ชื่อ-นามสกุล ผู้ติดต่อ + อีเมล + Line ID
```

**หมายเหตุ:** ถ้าลูกค้าตอบไม่ครบ ใส่ N/A แล้วทำงานต่อด้วยข้อมูลที่มี

### Step 2: สร้าง Client Folder Structure

ตำแหน่ง: ใน working directory ปัจจุบัน หรือ clients/[slug]/

```
clients/[slug-ชื่อลูกค้า]/
├── profile.md          ← ข้อมูลลูกค้าที่เก็บได้
├── baseline-audit.md   ← placeholder สำหรับ audit
├── citation-history.json ← เริ่มต้นว่าง []
└── assets/
    └── README.md       ← โฟลเดอร์สำหรับไฟล์ที่ลูกค้าส่งมา
```

### Step 3: สร้าง profile.md

```markdown
# Client Profile: [ชื่อลูกค้า]
Updated: [วันที่]


## Business Info
- Name TH: [ชื่อไทย]
- Name EN: [ชื่ออังกฤษ]
- URL: [URL]
- Industry: [vertical]
- Location: [ที่ตั้ง]
- Primary Language: Thai / English / Both


## Services
- [บริการ 1]
- [บริการ 2]
- [บริการ 3]


## Target Audience
- [กลุ่มเป้าหมาย]


## GEO Goals
- [สิ่งที่ลูกค้าอยากได้]


## Package & Budget
- Package: [Starter / Growth / Full]
- Budget: [จำนวน]
- Start Date: [วันที่]


## Contact
- Name: [ชื่อผู้ติดต่อ]
- Email: [email]
- Line: [Line ID]


## Notes
- [หมายเหตุพิเศษ]
```

### Step 4: Quick GEO Snapshot (ถ้ามี URL)

```
4.1 Fetch [URL]/robots.txt → ตรวจ AI crawler access
4.2 Fetch [URL]/llms.txt → มีหรือเปล่า
4.3 Fetch homepage → ตรวจ Schema markup, meta tags
4.4 ให้ Quick Citability Score (ประมาณ ไม่ต้อง full audit)
4.5 บันทึกผลใน baseline-audit.md
```

### Step 5: สร้าง Next Steps Plan

```
แนะนำ 3 Quick Wins ที่ทำได้ภายใน 7 วัน:
- Quick Win 1: [สิ่งที่แก้ได้ทันทีและเห็นผลชัด]
- Quick Win 2: [...]
- Quick Win 3: [...]

แนะนำ Package ที่เหมาะสม + ราคา (อ้างอิงจาก company.md)
แนะนำ Timeline ที่สมเหตุสมผล
```


## Vertical-Specific Questions

### คลินิกความงาม
- มีแพทย์ลงชื่อกี่คน? มีเลขใบอนุญาตไหม?
- ทำหัตถการอะไรบ้าง? (โบท็อกซ์, ฟิลเลอร์, เลเซอร์ ฯลฯ)

### โรงพยาบาล
- มี Accreditation อะไร? (JCI, HA)
- รับผู้ป่วยต่างชาติ (Medical Tourism) ไหม?

### โรงแรม
- กี่ดาว? มีกี่ห้อง?
- เน้น market ไหน? (นักท่องเที่ยว, MICE, honeymoon)

### คอนโด
- โครงการเสร็จแล้วหรือ pre-sale?
- ใกล้ BTS/MRT อะไร?


## Output
1. **clients/[slug]/profile.md** — Client profile สมบูรณ์
2. **clients/[slug]/baseline-audit.md** — Quick snapshot
3. **Summary ในแชท** — สรุป + Quick Wins + Package แนะนำ


---

## Reference Documents

Load these on demand using the Read tool:

- **Quality Rules**: `Read references/quality-rules.md`
