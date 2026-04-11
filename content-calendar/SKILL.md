---
name: content-calendar
description: วางแผน Content รายเดือนสำหรับลูกค้า GEO — เน้น content ที่ AI ชอบ cite (FAQ, How-to, Comparison) พร้อม brief ใช้เมื่อผู้ใช้พิมพ์: content, วางแผน content, content calendar, บทความ, แผน content, เขียนบทความ
---


# /content-calendar — Monthly Content Planning


## Goal
สร้างแผน content รายเดือนที่ตรงกับ vertical ของลูกค้า โดยเน้น content ที่ AI ชอบ cite — FAQ, How-to, Comparison, Expert Opinion


## Commands
```
/content-calendar [ชื่อลูกค้า]              → สร้าง calendar เดือนถัดไป
/content-calendar [ชื่อลูกค้า] [เดือน]      → สร้างสำหรับเดือนที่กำหนด
/content-calendar [ชื่อลูกค้า] --th         → เฉพาะ keywords ภาษาไทย
/content-calendar [ชื่อลูกค้า] --en         → เฉพาะ keywords ภาษาอังกฤษ
/content-calendar [ชื่อลูกค้า] --both       → Bilingual
/content-calendar ideas [vertical]          → ดู ideas ตาม industry (ไม่ต้องมี client)
```


## เดือน: [เดือน ปี]

| สัปดาห์ | วันที่ | หัวข้อ | ประเภท | Keywords | Schema | สถานะ |
|---------|--------|--------|--------|---------|--------|-------|
| 1 | [วัน] | [หัวข้อ TH] | FAQ | [keyword] | FAQPage | รอ |
| 1 | [วัน] | [หัวข้อ EN] | How-to | [keyword] | HowTo | รอ |
| 2 | [วัน] | [หัวข้อ] | Comparison | ... | Article | รอ |
| 2 | [วัน] | [หัวข้อ] | Expert | ... | Article | รอ |
| 3 | ... | | | | | |
| 4 | ... | | | | | |

รวม: [X] บทความ/เดือน
```

### Step 4: สร้าง Content Brief

สร้าง brief สำหรับแต่ละบทความ:

```markdown

## Brief: [ชื่อบทความ]
- Keywords หลัก: [keyword ภาษาไทย]
- Keywords รอง: [keyword อื่น]
- ความยาว: 600-1,000 คำ (FAQ), 1,500+ คำ (Guide)
- Schema ที่ต้องใส่: [FAQPage / HowTo / Article]
- โครงสร้าง:
  1. คำถามหลัก (H2)
  2. คำตอบสั้น 2-3 ประโยค (Answer First — AI ดึงส่วนนี้ cite)
  3. รายละเอียดเพิ่มเติม
  4. FAQ ย่อย 3-5 ข้อ
- CTA: [เช่น "นัดปรึกษาแพทย์ฟรี"]
- หมายเหตุ: [ข้อจำกัดตาม vertical]
```

### Step 5: Vertical-Specific Content Ideas

#### คลินิกความงาม
```
FAQ: โบท็อกซ์อยู่ได้นานแค่ไหน? | ฉีดฟิลเลอร์แล้วปวดไหม?
How-to: วิธีเตรียมตัวก่อนทำเลเซอร์ | ดูแลผิวหลังฉีดโบท็อกซ์
Comparison: Botox vs Filler | เลเซอร์ CO2 vs PicoSure
```

#### โรงพยาบาล
```
FAQ: ค่ารักษาพยาบาลเท่าไหร่? | รับประกันสุขภาพได้ไหม?
How-to: วิธีเตรียมตัวก่อนผ่าตัด | ขั้นตอนนัดหมายแพทย์
Expert: แพทย์แนะนำ: ควรตรวจอะไรเมื่ออายุเท่าไหร่?
```

#### โรงแรม
```
FAQ: Check-in/out เวลาไหน? | มีรับส่งสนามบินไหม?
How-to: วิธีจองห้องให้ได้ราคาดีที่สุด
Local Guide: 10 ร้านอาหารใกล้โรงแรม | กิจกรรมใน [จังหวัด]
```

#### คอนโด
```
FAQ: ราคาเริ่มต้นเท่าไหร่? | ผ่อนเดือนละเท่าไหร่?
Comparison: โซน [A] vs [B] ซื้อคอนโดที่ไหนคุ้มกว่า
How-to: วิธีเช็ค EIA ก่อนซื้อคอนโด | ขั้นตอนซื้อคอนโดครั้งแรก
```


## Output
1. **CONTENT-CALENDAR-[เดือน].md** บันทึกใน client folder
2. **Content Briefs** (ถ้าขอ)
3. **Summary ในแชท** — รายการหัวข้อ + priority


---

## Reference Documents

Load these on demand using the Read tool:

- **Steps**: `Read references/steps.md`
- **Quality Rules**: `Read references/quality-rules.md`
