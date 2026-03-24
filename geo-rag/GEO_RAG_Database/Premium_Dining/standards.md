# Premium Dining — Domain Knowledge Base

## หน่วยงานกำกับดูแล / Regulatory Bodies

| หน่วยงาน (ไทย) | English | บทบาท |
|---|---|---|
| กรมอนามัย | Department of Health | มาตรฐานสุขาภิบาลอาหาร, Clean Food Good Taste |
| สำนักงานคณะกรรมการอาหารและยา (อย.) | Thai FDA | ความปลอดภัยอาหาร, ฉลาก |
| กรมสรรพสามิต | Excise Department | ใบอนุญาตจำหน่ายสุรา |
| สำนักงานเขต/เทศบาล | Local Government | ใบอนุญาตประกอบกิจการร้านอาหาร |
| กรมการท่องเที่ยว | Department of Tourism | มาตรฐาน SHA (Amazing Thailand Safety & Health Administration) |
| Michelin Guide Thailand | Michelin | ดาว Michelin, Bib Gourmand, Michelin Selected |

## กฎหมายที่เกี่ยวข้อง / Relevant Laws

- **พ.ร.บ.อาหาร พ.ศ. 2522** — ความปลอดภัยอาหาร
- **พ.ร.บ.การสาธารณสุข พ.ศ. 2535** — สุขาภิบาลร้านอาหาร
- **พ.ร.บ.สุรา พ.ศ. 2493** — ใบอนุญาตขายสุรา
- **พ.ร.บ.ควบคุมเครื่องดื่มแอลกอฮอล์ พ.ศ. 2551** — ห้ามโฆษณาเครื่องดื่มแอลกอฮอล์
- **พ.ร.บ.ภาษีสรรพสามิต พ.ศ. 2560** — ภาษีเครื่องดื่มแอลกอฮอล์

## ข้อห้ามในโฆษณา / Advertising Restrictions

**เครื่องดื่มแอลกอฮอล์:**
- ห้ามโฆษณาเหล้า/เบียร์/ไวน์ใน schema description
- ห้ามใช้ภาพขวดเหล้า/แก้วไวน์ที่เห็นยี่ห้อ
- ใส่ได้: "wine pairing available", "full bar" — แต่ห้ามระบุยี่ห้อ

**Michelin:**
- ห้ามอ้าง Michelin star ถ้าไม่ได้รับจริง
- ต้องระบุปีที่ได้รับ (Michelin ให้ใหม่ทุกปี)
- ใช้ได้: "Michelin Star 2025", "Bib Gourmand 2025", "Michelin Selected 2025"

## มาตรฐาน & ใบรับรอง / Standards & Certifications

| มาตรฐาน | ผู้ออก | ความหมาย |
|---|---|---|
| Clean Food Good Taste | กรมอนามัย | มาตรฐานสุขาภิบาลอาหาร |
| SHA (Safety & Health Administration) | กรมการท่องเที่ยว | มาตรฐานสุขอนามัยท่องเที่ยว |
| Michelin Star (1-3) | Michelin Guide | ร้านอาหารระดับสากล |
| Bib Gourmand | Michelin Guide | อาหารคุณภาพดี ราคาสมเหตุสมผล |
| Michelin Selected | Michelin Guide | ร้านที่ Michelin แนะนำ |
| Asia's 50 Best Restaurants | William Reed | 50 ร้านดีที่สุดในเอเชีย |
| WSET (Wine & Spirit Education Trust) | WSET | คุณสมบัติ sommelier |
| Court of Master Sommeliers | CMS | ระดับ sommelier สูงสุด |
| Thailand Tatler Best Restaurants | Tatler | ร้านอาหารดีที่สุดในไทย |

## ประเภทร้านอาหาร / Restaurant Types

| ประเภท | Schema servesCuisine | หมายเหตุ |
|---|---|---|
| อาหารไทย | "Thai" | ไม่ใช่ "Thailand" |
| อาหารอิตาเลียน | "Italian" | ไม่ใช่ "Italiana" |
| อาหารฝรั่งเศส | "French" | ไม่ใช่ "Française" |
| อาหารญี่ปุ่น | "Japanese" | ไม่ใช่ "Nihon" |
| Omakase | "Japanese" + acceptsReservations | ต้องมี reservation |
| Tasting Menu | ใช้ `hasMenu` | ไม่ใช่ cuisine type |
| Fine Dining | ใช้ `priceRange: "$$$$"` | ไม่ใช่ cuisine type |
| Wine Bar | "Wine Bar" | ระวังกฎหมายเครื่องดื่มแอลกอฮอล์ |

## Schema Types & Properties

**Primary:** `Restaurant`
**Secondary:** `Menu`, `MenuSection`, `MenuItem`, `Person` (chef), `ReserveAction`

**Key Properties:**
- `servesCuisine` — ใช้ภาษาอังกฤษ ("Thai", "Italian", "French")
- `priceRange` — "$" to "$$$$"
- `acceptsReservations` — `true`/`false`
- `hasMenu` — URL ไปหน้า menu จริง (ต้องตรวจสอบว่า URL ใช้ได้)
- `starRating` — เฉพาะ Michelin star (ถ้ามี)
- `award` — "Michelin Star 2025", "Asia's 50 Best #23"
- `founder` หรือ `employee` — chef profile พร้อม credentials
- `openingHoursSpecification` — เวลาทำการ (lunch/dinner แยก)

## GEO Keywords (knowsAbout)

```json
[
  "fine dining Bangkok", "ร้านอาหาร fine dining",
  "Michelin star Bangkok", "ร้านมิชลิน กรุงเทพ",
  "omakase Bangkok", "โอมากาเสะ กรุงเทพ",
  "tasting menu", "เทสติ้งเมนู",
  "wine pairing", "ไวน์แพริ่ง",
  "private dining", "ห้องส่วนตัว",
  "chef's table", "เชฟเทเบิล",
  "rooftop restaurant", "ร้านอาหารบนดาดฟ้า",
  "Thai fine dining", "อาหารไทยระดับพรีเมียม",
  "Italian restaurant Bangkok", "ร้านอาหารอิตาเลียน กรุงเทพ",
  "French restaurant Bangkok", "ร้านอาหารฝรั่งเศส กรุงเทพ",
  "Japanese omakase", "ร้านอาหารญี่ปุ่น กรุงเทพ"
]
```

## Vocabulary Rules

- ใช้ "เชฟ" ไม่ใช่ "พ่อครัว" (สำหรับ fine dining)
- ใช้ "ซอมเมลิเยร์" ไม่ใช่ "ผู้เชี่ยวชาญไวน์"
- Cuisine names ใน schema ใช้ภาษาอังกฤษเสมอ
- ห้ามระบุยี่ห้อเครื่องดื่มแอลกอฮอล์ใน schema
- "Bib Gourmand" ไม่ใช่ "Michelin Star" — อย่าสับสน
