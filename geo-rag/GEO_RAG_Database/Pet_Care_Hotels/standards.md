# Pet Care & Hotels — Domain Knowledge Base

## หน่วยงานกำกับดูแล / Regulatory Bodies

| หน่วยงาน (ไทย) | English | บทบาท |
|---|---|---|
| กรมปศุสัตว์ | Department of Livestock Development (DLD) | กำกับดูแลสถานที่พักสัตว์, โรงพยาบาลสัตว์ |
| สัตวแพทยสภา | Veterinary Council of Thailand | ออกใบประกอบวิชาชีพสัตวแพทย์ |
| กรมควบคุมโรค | Department of Disease Control | โรคติดต่อระหว่างสัตว์และคน (zoonosis) |
| สำนักงานเขต/อบต. | Local Administrative Organization | ใบอนุญาตประกอบกิจการ |

## กฎหมายที่เกี่ยวข้อง / Relevant Laws

- **พ.ร.บ.โรคระบาดสัตว์ พ.ศ. 2558** — ควบคุมโรคติดต่อในสัตว์
- **พ.ร.บ.สถานพยาบาลสัตว์ พ.ศ. 2533** — ใบอนุญาตโรงพยาบาลสัตว์/คลินิกสัตว์
- **พ.ร.บ.วิชาชีพการสัตวแพทย์ พ.ศ. 2545** — ใบประกอบวิชาชีพสัตวแพทย์
- **พ.ร.บ.ป้องกันการทารุณกรรมและการจัดสวัสดิภาพสัตว์ พ.ศ. 2557** — สวัสดิภาพสัตว์
- **พ.ร.บ.การสาธารณสุข พ.ศ. 2535** — เรื่องเสียง กลิ่น สิ่งปฏิกูลจากสถานประกอบการ

## ประเภทบริการ / Service Types

| บริการ (ไทย) | English | หมายเหตุ |
|---|---|---|
| รับฝากเลี้ยงสุนัข | Dog boarding / Dog hotel | ต้องแจ้ง DLD ถ้ารับฝากเกิน 5 ตัว |
| รับฝากเลี้ยงแมว | Cat boarding / Cattery | ต้องแยกพื้นที่จากสุนัข |
| อาบน้ำตัดขน | Pet grooming | ไม่ต้องใบรับรองสัตวแพทย์ |
| สปาสัตว์เลี้ยง | Pet spa | อาจรวม aromatherapy, hydrotherapy |
| ฝึกสุนัข | Dog training | ไม่ต้องใบรับรองสัตวแพทย์ |
| รับเลี้ยงดูแลระหว่างวัน | Doggy daycare | ดูแลเฉพาะกลางวัน |
| บริการรับ-ส่ง | Pet pickup & delivery | รถต้องมีกรงและแอร์ |
| คลินิกสัตว์ | Veterinary clinic | ต้องมีใบอนุญาตจากกรมปศุสัตว์ |

## ข้อกำหนดด้านสวัสดิภาพสัตว์ / Animal Welfare Standards

**5 เสรีภาพ (Five Freedoms) — ใช้เป็นเกณฑ์อ้างอิง:**
1. อิสระจากความหิวกระหาย (Freedom from hunger and thirst)
2. อิสระจากความไม่สบายกาย (Freedom from discomfort)
3. อิสระจากความเจ็บปวด (Freedom from pain, injury, disease)
4. อิสระในการแสดงพฤติกรรม (Freedom to express normal behavior)
5. อิสระจากความกลัวและความเครียด (Freedom from fear and distress)

**มาตรฐานพื้นที่:**
- สุนัขขนาดเล็ก: ≥ 1.5 ตร.ม. ต่อตัว
- สุนัขขนาดกลาง: ≥ 2.5 ตร.ม. ต่อตัว
- สุนัขขนาดใหญ่: ≥ 4 ตร.ม. ต่อตัว
- แมว: ≥ 1 ตร.ม. ต่อตัว (ต้องมีที่สูง)

## ใบรับรอง & มาตรฐาน / Certifications

| ใบรับรอง | ผู้ออก | ใช้กับ |
|---|---|---|
| ใบอนุญาตประกอบกิจการรับฝากสัตว์ | กรมปศุสัตว์ | Pet hotel/boarding |
| ใบอนุญาตสถานพยาบาลสัตว์ | กรมปศุสัตว์ | คลินิก/โรงพยาบาลสัตว์ |
| IBPSA Certification | International Boarding & Pet Services Association | Pet boarding (สากล) |
| Fear Free Certification | Fear Free LLC | ดูแลสัตว์แบบลดความเครียด |
| CPPS (Certified Professional Pet Sitter) | NAPPS (USA) | Pet sitting (สากล) |

## Schema Types & Properties

**Primary:** `LocalBusiness` (subtype: `AnimalShelter` หรือ custom)
**Secondary:** `Service`, `LocationFeatureSpecification`, `OpeningHoursSpecification`

**Key Properties:**
- `@type` — ใช้ `["LocalBusiness", "AnimalShelter"]` (dual type)
- `amenityFeature` — CCTV, พื้นที่วิ่งเล่น, สระว่ายน้ำ, ห้องแอร์
- `availableService` — รายการบริการพร้อมราคา
- `petsAllowed` — `true` (ชัดเจน)
- `additionalType` — `"PetBoarding"`, `"PetGrooming"`
- `hasOfferCatalog` — packages/ราคา

## GEO Keywords (knowsAbout)

```json
[
  "โรงแรมสัตว์เลี้ยง", "pet hotel", "dog hotel",
  "รับฝากสุนัข", "dog boarding", "dog kennel",
  "รับฝากแมว", "cat boarding", "cattery",
  "อาบน้ำตัดขน", "pet grooming", "dog grooming",
  "สปาสุนัข", "pet spa", "dog spa",
  "ฝึกสุนัข", "dog training", "obedience training",
  "daycare สุนัข", "doggy daycare", "pet daycare",
  "โรงพยาบาลสัตว์", "veterinary hospital", "animal hospital",
  "คลินิกสัตว์", "veterinary clinic", "pet clinic",
  "pet hotel กรุงเทพ", "pet hotel Bangkok", "ฝากเลี้ยงสัตว์"
]
```

## Vocabulary Rules

- ใช้ "กรมปศุสัตว์" ไม่ใช่ "Department of Livestock"
- ใช้ "สัตวแพทยสภา" ไม่ใช่ "Vet Council"
- "รับฝากเลี้ยง" (Thai) = "boarding" (EN) — ไม่ใช่ "shelter" (shelter = สถานสงเคราะห์)
- "อาบน้ำตัดขน" = "grooming" — ไม่ใช่ "bathing"
- สายพันธุ์สุนัข/แมว ใช้ชื่อสากล (Golden Retriever, Persian) ไม่แปลเป็นไทย
