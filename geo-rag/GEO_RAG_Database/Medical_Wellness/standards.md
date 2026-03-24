# Medical & Wellness — Domain Knowledge Base

## หน่วยงานกำกับดูแล / Regulatory Bodies

| หน่วยงาน (ไทย) | English | บทบาท |
|---|---|---|
| กระทรวงสาธารณสุข (สธ.) | Ministry of Public Health (MOPH) | กำกับดูแลสถานพยาบาลทั้งหมด |
| สำนักงานคณะกรรมการอาหารและยา (อย.) | Thai FDA | อนุมัติยา เครื่องมือแพทย์ อาหารเสริม |
| แพทยสภา | Medical Council of Thailand | ออกใบประกอบวิชาชีพเวชกรรม |
| ทันตแพทยสภา | Dental Council of Thailand | ออกใบประกอบวิชาชีพทันตกรรม |
| สภาเภสัชกรรม | Pharmacy Council of Thailand | ออกใบประกอบวิชาชีพเภสัชกรรม |
| กรมสนับสนุนบริการสุขภาพ (สบส.) | Department of Health Service Support | ออกใบอนุญาตสถานพยาบาล |
| สำนักงานมาตรฐานผลิตภัณฑ์อุตสาหกรรม (สมอ.) | Thai Industrial Standards Institute (TISI) | มาตรฐาน มอก. เครื่องมือแพทย์ |

## กฎหมายที่เกี่ยวข้อง / Relevant Laws

- **พ.ร.บ.สถานพยาบาล พ.ศ. 2541** — ใบอนุญาตประกอบกิจการสถานพยาบาล
- **พ.ร.บ.วิชาชีพเวชกรรม พ.ศ. 2525** — ใบประกอบวิชาชีพแพทย์
- **พ.ร.บ.ยา พ.ศ. 2510** — ควบคุมยาและเวชภัณฑ์
- **พ.ร.บ.เครื่องมือแพทย์ พ.ศ. 2551** — ควบคุมเครื่องมือแพทย์
- **พ.ร.บ.คุ้มครองผู้บริโภค พ.ศ. 2522** — ห้ามโฆษณาเกินจริง
- **ประกาศกระทรวงสาธารณสุข เรื่อง การโฆษณาสถานพยาบาล** — ห้ามรับประกันผลการรักษา

## ข้อห้ามในการโฆษณา / Advertising Restrictions

**ห้ามเด็ดขาด (ใส่ใน schema description ไม่ได้):**
- รับประกันผลการรักษา ("หายแน่ 100%", "ผลลัพธ์ถาวร")
- อ้างว่าดีกว่าสถานพยาบาลอื่น
- ใช้ราคาล่อ ("ลดราคา 90%")
- อ้างผลลัพธ์ before/after โดยไม่มี disclaimer
- อ้าง testimonial ที่เป็นการรับรองผลการรักษา

**ใส่ได้:**
- ชื่อบริการ, ราคาปกติ, เวลาทำการ
- คุณสมบัติแพทย์ (วุฒิ, สถาบัน, ใบรับรอง)
- ใบอนุญาตสถานพยาบาล
- มาตรฐานที่ได้รับ (HA, JCI)

## ใบรับรอง & มาตรฐาน / Certifications

| ใบรับรอง | ผู้ออก | ใช้กับ |
|---|---|---|
| HA (Hospital Accreditation) | สถาบันรับรองคุณภาพสถานพยาบาล (สรพ.) | โรงพยาบาล |
| JCI (Joint Commission International) | JCI (USA) | โรงพยาบาลมาตรฐานสากล |
| ISO 15189 | ISO | ห้องปฏิบัติการทางการแพทย์ |
| ISO 15190 | ISO | ความปลอดภัยห้องปฏิบัติการ |
| GMP (Good Manufacturing Practice) | อย. | โรงงานผลิตยา/เครื่องสำอาง |
| AACI (American Accreditation Commission International) | AACI | คลินิกเฉพาะทาง |
| ISPE (International Society for Pharmaceutical Engineering) | ISPE | Clean room standards |

## Schema Types & Properties

**Primary:** `MedicalClinic`, `Hospital`, `MedicalBusiness`
**Secondary:** `Physician`, `MedicalTherapy`, `MedicalProcedure`, `MedicalSpecialty`

**Key Properties:**
- `medicalSpecialty` — ใช้ Schema.org enums: `Dermatology`, `PlasticSurgery`, `Oncology` ฯลฯ
- `availableService` — รายการบริการ (ต้องเป็นชื่อบริการจริง ไม่ใช่โฆษณา)
- `hasCredential` — ใบรับรอง HA, JCI, ISO
- `alumniOf` — สถาบันที่แพทย์จบ (สำคัญมากสำหรับ E-E-A-T)
- `memberOf` — สมาชิกสมาคมแพทย์ (ราชวิทยาลัย, สมาคมเฉพาะทาง)

## GEO Keywords (knowsAbout)

```json
[
  "คลินิกเสริมความงาม", "aesthetic clinic", "medical spa",
  "ศัลยกรรมตกแต่ง", "plastic surgery", "cosmetic surgery",
  "เลเซอร์ผิวหน้า", "laser treatment", "skin rejuvenation",
  "ฉีดโบท็อกซ์", "Botox injection", "botulinum toxin",
  "ฉีดฟิลเลอร์", "dermal filler", "hyaluronic acid",
  "anti-aging", "ชะลอวัย", "regenerative medicine",
  "stem cell therapy", "สเต็มเซลล์", "เซลล์บำบัด",
  "IV therapy", "วิตามินทางหลอดเลือด", "IV drip",
  "เวชศาสตร์ชะลอวัย", "longevity medicine", "functional medicine",
  "ตรวจสุขภาพ", "health checkup", "executive checkup",
  "ทันตกรรม", "dental care", "cosmetic dentistry"
]
```

## Vocabulary Rules

- ใช้ "กระทรวงสาธารณสุข" ไม่ใช่ "Ministry of Health" (เมื่อเขียนภาษาไทย)
- ใช้ "อย." ไม่ใช่ "FDA Thailand"
- ใช้ "แพทยสภา" ไม่ใช่ "Thai Medical Council"
- ใช้ "สรพ." สำหรับ HA accreditation body
- ชื่อราชวิทยาลัย เช่น "ราชวิทยาลัยศัลยแพทย์แห่งประเทศไทย"
