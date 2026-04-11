---
name: weekly-report
description: สร้างรายงานสรุปสัปดาห์สำหรับลูกค้า GEO และ internal summary สำหรับ owner — scheduled ทุกวันจันทร์ ใช้เมื่อผู้ใช้พิมพ์: weekly report, รายงานสัปดาห์, สรุปสัปดาห์, weekly, report, รายงาน
---


# /weekly-report — Weekly Status Report


## Goal
สร้างรายงานสรุปสัปดาห์ที่ผ่านมาสำหรับลูกค้าแต่ละราย และ internal summary สำหรับ owner


## Commands
```
/weekly-report                          → รายงานทุกลูกค้า
/weekly-report [ชื่อลูกค้า]            → รายงานลูกค้ารายเดียว
/weekly-report --internal               → Internal summary สำหรับ owner เท่านั้น
/weekly-report [ชื่อลูกค้า] --send     → ส่งผ่าน Gmail อัตโนมัติ
```


## สรุปสัปดาห์นี้

**สิ่งที่เสร็จแล้ว:**
- [งาน 1]
- [งาน 2]
- [งาน 3]

**ผลที่เห็นได้:**
- GEO Score: [ก่อน] → [หลัง] (+X คะแนน)
- Citations ใหม่: [จำนวน] ครั้ง ใน [platform]
- Content ที่ถูก cite: "[หัวข้อ]" ใน [AI platform]

**สัปดาห์หน้าจะทำ:**
- [งาน 1]
- [งาน 2]

**ต้องการจากลูกค้า:** (ถ้ามี)
- [รายการที่รอลูกค้า]

---
*รายงานส่งทุกวันจันทร์ | ติดต่อ: [email/Line]*
```

### Step 3: สร้าง Internal Summary (สำหรับ owner)

```markdown
# Internal Weekly Summary
**สัปดาห์:** [วันที่]


## Dashboard ภาพรวม
| ลูกค้า | Package | สถานะ | งานค้าง | Citation |
|--------|---------|-------|---------|---------|
| [ลูกค้า 1] | Retainer | On Track | 0 | 3 |
| [ลูกค้า 2] | Audit | ล่าช้า | 2 | - |


## รายได้สัปดาห์นี้
- Invoice ส่งแล้ว: [จำนวน] บาท
- รอรับชำระ: [จำนวน] บาท
- Overdue: [จำนวน] บาท


## Opportunities
- Lead ใหม่: [จำนวน]
- Proposal รอตอบรับ: [จำนวน]


## Focus สัปดาห์หน้า
1. [Priority 1]
2. [Priority 2]
3. [Priority 3]


## Scheduled Run
- **ทุกวันจันทร์ 8:00 AM** → /weekly-report
- ต้องรัน manually หรือตั้ง scheduled task


## Output
1. **WEEKLY-REPORT-[วันที่].md** ใน client folder (ส่งลูกค้า)
2. **INTERNAL-SUMMARY-[วันที่].md** ใน GEO root (สำหรับ owner)
3. **Email Draft** (ถ้าใช้ --send)


---

## Reference Documents

Load these on demand using the Read tool:

- **Quality Rules**: `Read references/quality-rules.md`

---

## Templates

Load these on demand using the Read tool:

- **Steps**: `Read templates/steps.md`
- **Blockers**: `Read templates/blockers.md`
