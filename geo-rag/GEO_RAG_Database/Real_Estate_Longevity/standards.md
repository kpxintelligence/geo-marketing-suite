# Real Estate & Longevity Living — Domain Knowledge Base

## หน่วยงานกำกับดูแล / Regulatory Bodies

| หน่วยงาน (ไทย) | English | บทบาท |
|---|---|---|
| กรมที่ดิน | Department of Lands | โอนกรรมสิทธิ์, ทะเบียนที่ดิน |
| กรมโยธาธิการและผังเมือง | Department of Public Works and Town & Country Planning | ผังเมือง, ใบอนุญาตก่อสร้าง |
| สำนักงานคณะกรรมการคุ้มครองผู้บริโภค (สคบ.) | Office of the Consumer Protection Board (OCPB) | คุ้มครองผู้ซื้ออสังหาริมทรัพย์ |
| การเคหะแห่งชาติ (กคช.) | National Housing Authority (NHA) | มาตรฐานที่อยู่อาศัย |
| สำนักงานนโยบายและแผนทรัพยากรธรรมชาติและสิ่งแวดล้อม (สผ.) | ONEP | EIA (Environmental Impact Assessment) |
| กรมอนามัย | Department of Health | มาตรฐานสุขภาพผู้สูงอายุ |
| กรมกิจการผู้สูงอายุ | Department of Older Persons | นโยบายผู้สูงอายุ |

## กฎหมายที่เกี่ยวข้อง / Relevant Laws

- **พ.ร.บ.อาคารชุด พ.ศ. 2522** — กรรมสิทธิ์คอนโดมิเนียม, สัดส่วนต่างชาติ (≤49%)
- **พ.ร.บ.จัดสรรที่ดิน พ.ศ. 2543** — หมู่บ้านจัดสรร
- **พ.ร.บ.ควบคุมอาคาร พ.ศ. 2522** — ใบอนุญาตก่อสร้าง, มาตรฐานอาคาร
- **พ.ร.บ.ผู้สูงอายุ พ.ศ. 2546** — สิทธิผู้สูงอายุ
- **พ.ร.บ.สิ่งแวดล้อม พ.ศ. 2535** — EIA สำหรับโครงการขนาดใหญ่
- **ประกาศ สคบ. เรื่อง สัญญาจะซื้อจะขาย** — คุ้มครองผู้ซื้อห้องชุด/บ้านจัดสรร
- **กฎหมายผังเมือง** — โซนสี (ที่อยู่อาศัย/พาณิชย์/อุตสาหกรรม)

## ประเภทโครงการ Longevity Living / Project Types

| ประเภท | ลักษณะ | กลุ่มเป้าหมาย |
|---|---|---|
| Wellness Village | หมู่บ้านสุขภาพ พร้อมคลินิก/สปา | ผู้สูงอายุ + expats |
| Senior Living Community | ชุมชนผู้สูงอายุ พร้อมบริการดูแล | ผู้สูงอายุ 55+ |
| Retirement Residence | ที่พักผู้เกษียณ | ผู้เกษียณ ไทย/ต่างชาติ |
| Longevity Hub | ศูนย์สุขภาพครบวงจร | ทุกวัย เน้น wellness |
| Medical Residence | ที่อยู่อาศัยพร้อมบริการทางการแพทย์ | ผู้ป่วย/ผู้สูงอายุ |
| Co-living Space | ที่อยู่อาศัยร่วม เน้น community | คนรุ่นใหม่ + ผู้สูงอายุ |

## มาตรฐาน & ใบรับรอง / Standards & Certifications

| มาตรฐาน | ผู้ออก | ใช้กับ |
|---|---|---|
| มอก. 2208 (Universal Design) | สมอ. | การออกแบบเพื่อทุกคน |
| WELL Building Standard | IWBI (International WELL Building Institute) | อาคารเพื่อสุขภาพ |
| LEED Certification | USGBC | อาคารประหยัดพลังงาน |
| FITWEL | Center for Active Design | อาคารส่งเสริมสุขภาพ |
| TREES (Thai's Rating of Energy and Environmental Sustainability) | สถาบันอาคารเขียวไทย | อาคารเขียวมาตรฐานไทย |
| EIA Approval | สผ. | ผ่านการประเมินผลกระทบสิ่งแวดล้อม |
| HA (Hospital Accreditation) | สรพ. | คลินิกในโครงการ (ถ้ามี) |

## สิ่งอำนวยความสะดวก / Amenity Features

**ด้านสุขภาพ (Medical/Wellness):**
- คลินิกในโครงการ (on-site clinic)
- ห้องฉุกเฉิน 24 ชม. (24-hour emergency room)
- ระบบ nurse call
- กายภาพบำบัด (physiotherapy)
- สปา/wellness center

**ด้าน Universal Design:**
- ทางลาด wheelchair
- ลิฟต์สำหรับเตียงเข็น
- ราวจับในห้องน้ำ
- พื้นกันลื่น
- ป้ายอักษรเบรลล์

**ด้านชุมชน (Community):**
- ห้องกิจกรรมรวม (community hall)
- สวนสุขภาพ (healing garden)
- สระว่ายน้ำ (swimming pool)
- ฟิตเนส (fitness center)
- ห้องสมุด (library)
- ร้านอาหารเพื่อสุขภาพ (healthy dining)

## Schema Types & Properties

**Primary:** `RealEstateAgent`, `LodgingBusiness`, `Residence`
**Secondary:** `Product`, `Offer`, `LocationFeatureSpecification`, `Place`

**Key Properties:**
- `@type` — ใช้ `["RealEstateAgent", "LodgingBusiness"]` หรือ `Residence`
- `amenityFeature` — รายการสิ่งอำนวยความสะดวก (ต้องเป็นจริง)
- `hasOfferCatalog` — ประเภทห้อง/บ้าน พร้อมราคา
- `hasCredential` — WELL, LEED, TREES, EIA
- `geo` — พิกัด GPS ของโครงการ
- `numberOfRooms` — จำนวนยูนิต
- `petsAllowed` — อนุญาตสัตว์เลี้ยงหรือไม่

## GEO Keywords (knowsAbout)

```json
[
  "senior living Thailand", "ชุมชนผู้สูงอายุ",
  "retirement home Bangkok", "บ้านพักผู้สูงอายุ",
  "wellness village", "หมู่บ้านสุขภาพ",
  "longevity living", "ที่อยู่อาศัยเพื่อสุขภาพ",
  "active aging", "สูงวัยอย่างมีคุณภาพ",
  "universal design", "การออกแบบเพื่อทุกคน",
  "WELL certified building", "อาคารมาตรฐาน WELL",
  "senior care facility", "สถานดูแลผู้สูงอายุ",
  "retirement community Thailand", "ชุมชนผู้เกษียณ ประเทศไทย",
  "medical residence", "ที่พักพร้อมบริการทางการแพทย์",
  "assisted living", "ดูแลผู้สูงอายุ",
  "aging in place", "แก่ตัวที่บ้าน"
]
```

## Vocabulary Rules

- ใช้ "ผู้สูงอายุ" ไม่ใช่ "คนแก่" (สุภาพ)
- ใช้ "สคบ." ไม่ใช่ "Consumer Protection Board"
- ใช้ "EIA" ได้ทั้งไทยและอังกฤษ (เป็นที่รู้จักดี)
- ราคาในไทยใช้ "บาท" ไม่ใช่ "THB" ในภาษาไทย แต่ schema ใช้ "THB"
- "คอนโดมิเนียม" ใช้ได้ (เป็นคำทับศัพท์ที่ยอมรับ)
- ห้ามอ้างราคาใน schema ถ้ายังไม่ยืนยันกับลูกค้า — ใส่ "PENDING"

## ข้อควรระวัง / Cautions

- **สัดส่วนต่างชาติ:** คอนโดฯ ต่างชาติถือได้ไม่เกิน 49% — ห้ามใส่ใน schema ว่า "freehold for foreigners" ถ้าไม่ใช่
- **Medical claims:** ถ้าโครงการอ้างว่ามีคลินิก 24 ชม. ต้องยืนยันว่ามีใบอนุญาตจริง
- **EIA:** โครงการเกิน 80 ยูนิตต้องมี EIA — ถ้าอ้างในกรณีที่ยังไม่ผ่าน จะผิดกฎหมาย
- **ราคา:** ราคาอสังหาฯ เปลี่ยนบ่อย — ใส่ `validThrough` เสมอ
