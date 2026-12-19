---
name: audit-delivery
description: แพ็ครายงาน GEO Audit ส่งลูกค้า — รวบรวม deliverables สร้าง Executive Summary, Client Report ทั้ง TH/EN, Email Draft ใช้เมื่อผู้ใช้พิมพ์: ส่งงาน, delivery, แพ็ครายงาน, ส่งรายงาน, audit delivery, ส่งลูกค้า
---


# /audit-delivery — Pack & Deliver Audit Reports


## Goal
รวบรวมผลจาก audit ทั้งหมด จัดทำ deliverable ครบชุด พร้อมส่งลูกค้า ทำให้ขั้นตอนส่งงานเป็น standard เดียวกันทุกโปรเจกต์


## Commands
```
/audit-delivery [ชื่อลูกค้า]           → แพ็ครายงานจาก folder ของลูกค้า
/audit-delivery [ชื่อลูกค้า] --email   → สร้าง email draft ส่งลูกค้าด้วย
/audit-delivery [ชื่อลูกค้า] --th      → version ภาษาไทยเท่านั้น
/audit-delivery [ชื่อลูกค้า] --en      → version ภาษาอังกฤษเท่านั้น
```


## Steps

### Step 1: รวบรวมไฟล์จาก Client Folder
```
อ่านไฟล์เหล่านี้จาก clients/[ชื่อลูกค้า]/:
1.1 profile.md         → ข้อมูลพื้นฐานลูกค้า
1.2 GEO-AUDIT-REPORT.md  → ผลการ audit เต็ม
1.3 baseline-audit.md  → ข้อมูล baseline
1.4 citation-history.json → ประวัติ citations

ถ้าไฟล์ไหนยังไม่มี → บอก user ว่าขาดไฟล์อะไรและต้องทำก่อน
```

### Step 2: สร้าง Executive Summary (สำหรับผู้บริหาร อ่านจบใน 2 นาที)

```markdown

## GEO Score ของคุณ: [XX]/100

**สถานะ:** [อธิบายเข้าใจง่าย ไม่ใช้ jargon]


## เราพบอะไรบ้าง?

### สิ่งดีที่คุณมีอยู่แล้ว
- [จุดแข็ง 1]
- [จุดแข็ง 2]

### สิ่งที่ทำให้ AI ยังไม่แนะนำคุณ
- [ปัญหา 1 — อธิบายให้เข้าใจโดยไม่ต้องรู้ technical]
- [ปัญหา 2]


## สิ่งที่เราจะทำให้ใน 30 วัน
| สัปดาห์ | งาน | ผลที่คาดหวัง |
|---------|-----|------------|
| 1 | ... | ... |
| 2 | ... | ... |
| 3-4 | ... | ... |


## Next Step
[Package แนะนำ]: [ราคา]
→ นัดประชุม 30 นาทีเพื่อดูผล Audit ด้วยกัน
```

**สร้าง 2 versions:**
- **GEO-CLIENT-REPORT-TH.md** — ภาษาไทย
- **GEO-CLIENT-REPORT-EN.md** — ภาษาอังกฤษ

### Step 4: สร้าง Email Draft (--email flag)

```
Subject: รายงาน GEO Audit — [ชื่อลูกค้า] พร้อมส่งแล้ว

เรียน คุณ [ชื่อผู้ติดต่อ],

[เกริ่นนำสั้นๆ 2-3 ประโยค]
[สรุป GEO Score และ highlight สำคัญ]
[Next step ที่แนะนำ]
[Call to Action → นัดคุยผล]

ขอบคุณครับ/ค่ะ
[ชื่อ Agency]
```

### Step 5: Quality Check

```
ตรวจสอบก่อนส่ง:
[ ] คะแนนทุกตัวสอดคล้องกันระหว่างไฟล์
[ ] ชื่อลูกค้าถูกต้องทุกที่ (ไม่มีชื่อลูกค้าอื่นหลุดมา!)
[ ] Action Plan เป็น actionable จริง ไม่ใช่แค่ทั่วไป
[ ] มี Timeline ชัดเจน
[ ] ภาษาอังกฤษถูก grammar
[ ] ไม่มี sensitive data ของลูกค้าอื่นหลุด
```


## Output
1. **GEO-CLIENT-REPORT-TH.md** — รายงานภาษาไทย พร้อมส่ง
2. **GEO-CLIENT-REPORT-EN.md** — รายงานภาษาอังกฤษ พร้อมส่ง
3. **DELIVERY-CHECKLIST.md** — checklist ยืนยันว่าส่งครบ
4. **Email Draft** (ถ้าใช้ --email flag)


---

## Reference Documents

Load these on demand using the Read tool:

- **Quality Rules**: `Read references/quality-rules.md`

---

## Templates

Load these on demand using the Read tool:

- **[ชื่อลูกค้า] — GEO Audit Summary**: `Read templates/geo-audit-summary.md`
