# Real Estate — Domain Knowledge

**Last verified:** 2026-03-09
**Source:** Training data (May 2025 cutoff) — ⚠️ Run `/knowledge-updater --update real-estate` for latest

---

## Industry Overview (Thailand)

### Market Segments
| Segment | Thai Term | Target Buyers |
|---|---|---|
| Condominium | คอนโดมิเนียม/อาคารชุด | Young professionals, investors, expats |
| Townhouse | ทาวน์เฮาส์/ทาวน์โฮม | Small families |
| Single House | บ้านเดี่ยว | Families |
| Twin House | บ้านแฝด | Families (budget) |
| Commercial | อาคารพาณิชย์ | Business owners |
| Land | ที่ดินเปล่า | Investors, developers |
| Luxury Villa | บ้านหรู/วิลล่า | High-net-worth, expats |

### Key Players
- **Developers:** AP Thailand, Sansiri, Land & Houses, Pruksa, SC Asset, Origin Property, Ananda Development, Quality Houses
- **Portals:** DDproperty, Hipflat, Baania, FazWaz, Thailand-Property
- **Agencies:** CBRE Thailand, JLL, Knight Frank, Colliers

---

## Thai Regulatory Bodies

| หน่วยงาน (Thai) | English | หน้าที่ |
|---|---|---|
| กรมที่ดิน | Department of Lands | จดทะเบียนสิทธิ์, โอนกรรมสิทธิ์ |
| สำนักงานคณะกรรมการคุ้มครองผู้บริโภค (สคบ.) | Office of the Consumer Protection Board | คุ้มครองผู้ซื้อ, โฆษณาอสังหา |
| กรมโยธาธิการและผังเมือง | Department of Public Works and Town & Country Planning | ผังเมือง, ข้อบังคับก่อสร้าง |
| การเคหะแห่งชาติ | National Housing Authority | ที่อยู่อาศัยสำหรับผู้มีรายได้น้อย |
| ธนาคารอาคารสงเคราะห์ (ธอส.) | Government Housing Bank (GHB) | สินเชื่อที่อยู่อาศัย |

### Key Laws
- **พ.ร.บ. อาคารชุด พ.ศ. 2522** (Condominium Act) — กำกับคอนโด, foreign quota 49%
- **พ.ร.บ. การจัดสรรที่ดิน พ.ศ. 2543** (Land Allocation Act) — กำกับหมู่บ้านจัดสรร
- **ประมวลกฎหมายที่ดิน** (Land Code) — กรรมสิทธิ์ที่ดิน
- **กฎหมายผังเมือง** (Town Planning Act) — ข้อบังคับการใช้ที่ดิน

---

## Foreign Ownership Rules (Critical for Content)

### What Foreigners CAN Own
- **Condominium freehold** — up to 49% of total units in a building
- **Leasehold** — up to 30 years (renewable) for land/houses
- **BOI-approved companies** — can own land for business

### What Foreigners CANNOT Own
- **Land** — foreigners cannot own land directly
- **House on own land** — can own building but not the land
- **More than 49% of condo units** — per building limit

### Common Workarounds (for content accuracy)
- Thai company structure (controversial, legal gray area)
- Long-term lease (30+30+30 years)
- Usufruct rights
- Marriage to Thai national (still cannot own land in own name)

⚠️ **Content Warning:** Always recommend consulting a lawyer for specific cases. Never guarantee foreign ownership structures.

---

## Schema.org Markup

### Real Estate Agent
```json
{
  "@context": "https://schema.org",
  "@type": "RealEstateAgent",
  "name": "ชื่อบริษัท",
  "alternateName": "Company Name",
  "description": "บริษัทพัฒนาอสังหาริมทรัพย์ชั้นนำ",
  "url": "https://example.com",
  "telephone": "+66-2-xxx-xxxx",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 ถนนรัชดาภิเษก",
    "addressLocality": "กรุงเทพมหานคร",
    "postalCode": "10310",
    "addressCountry": "TH"
  },
  "areaServed": [
    {"@type": "City", "name": "กรุงเทพมหานคร"},
    {"@type": "City", "name": "นนทบุรี"},
    {"@type": "City", "name": "ปทุมธานี"}
  ],
  "sameAs": [
    "https://www.facebook.com/companyname",
    "https://www.ddproperty.com/agent/companyname"
  ]
}
```

### Property Listing (Condo)
```json
{
  "@context": "https://schema.org",
  "@type": "Apartment",
  "name": "ชื่อโครงการ - ห้อง 1 Bed",
  "alternateName": "Project Name - 1 Bedroom",
  "description": "คอนโด 1 ห้องนอน ใกล้ BTS อโศก ชั้น 25 วิวเมือง",
  "url": "https://example.com/listing/123",
  "numberOfRooms": "2",
  "numberOfBedrooms": "1",
  "numberOfBathroomsTotal": "1",
  "floorSize": {
    "@type": "QuantitativeValue",
    "value": "35",
    "unitCode": "MTK"
  },
  "floorLevel": "25",
  "yearBuilt": "2024",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "ซอยสุขุมวิท 21",
    "addressLocality": "กรุงเทพมหานคร",
    "addressRegion": "วัฒนา",
    "postalCode": "10110",
    "addressCountry": "TH"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "13.7380",
    "longitude": "100.5610"
  },
  "amenityFeature": [
    {"@type": "LocationFeatureSpecification", "name": "Swimming Pool"},
    {"@type": "LocationFeatureSpecification", "name": "Fitness Center"},
    {"@type": "LocationFeatureSpecification", "name": "Sky Lounge"},
    {"@type": "LocationFeatureSpecification", "name": "Parking"}
  ],
  "offers": {
    "@type": "Offer",
    "price": "5500000",
    "priceCurrency": "THB",
    "availability": "https://schema.org/InStock",
    "businessFunction": "http://purl.org/goodrelations/v1#Sell"
  },
  "image": [
    "https://example.com/unit-livingroom.jpg",
    "https://example.com/unit-bedroom.jpg",
    "https://example.com/unit-view.jpg"
  ]
}
```

### Single House
```json
{
  "@context": "https://schema.org",
  "@type": "House",
  "name": "บ้านเดี่ยว โครงการ [ชื่อ]",
  "numberOfRooms": "6",
  "numberOfBedrooms": "3",
  "numberOfBathroomsTotal": "3",
  "floorSize": {
    "@type": "QuantitativeValue",
    "value": "180",
    "unitCode": "MTK",
    "name": "พื้นที่ใช้สอย"
  },
  "lotSize": {
    "@type": "QuantitativeValue",
    "value": "200",
    "unitCode": "MTK",
    "name": "พื้นที่ดิน (50 ตร.วา)"
  },
  "offers": {
    "@type": "Offer",
    "price": "8900000",
    "priceCurrency": "THB"
  }
}
```

---

## Thai Property Keywords

### High-Volume Keywords
| Keyword (Thai) | English | Intent |
|---|---|---|
| คอนโด [ทำเล] ราคาถูก | Cheap condo [location] | Transactional |
| บ้านเดี่ยว [ทำเล] | Single house [location] | Commercial |
| คอนโดใกล้ BTS [สถานี] | Condo near BTS [station] | Local |
| ทาวน์โฮม ราคาไม่เกิน [X] ล้าน | Townhome under [X] million | Transactional |
| รีวิว [ชื่อโครงการ] | [Project] review | Commercial |
| คอนโดน่าลงทุน 2026 | Best condo investment 2026 | Informational |
| บ้านจัดสรร [ย่าน] | Housing estate [area] | Commercial |
| เปรียบเทียบ [โครงการ A] vs [โครงการ B] | Compare [A] vs [B] | Commercial |

### Location-Based (Bangkok)
- คอนโดสุขุมวิท, คอนโดสีลม, คอนโดรัชดา
- คอนโดใกล้ BTS อโศก/ทองหล่อ/เอกมัย/อารีย์
- คอนโดใกล้ MRT ลาดพร้าว/พหลโยธิน/สุทธิสาร
- บ้านบางนา, บ้านรังสิต, บ้านบางแค

---

## Content Strategy for AI Citation

### Property Listing Content Template
```markdown
# [ชื่อโครงการ] — [ทำเล]

## ภาพรวมโครงการ
- **ประเภท:** คอนโดมิเนียม / บ้านเดี่ยว / ทาวน์โฮม
- **Developer:** [ชื่อบริษัท]
- **ที่ตั้ง:** [ที่อยู่เต็ม]
- **ใกล้:** [BTS/MRT สถานี], [landmark]
- **ราคาเริ่มต้น:** ฿[price]
- **ขนาด:** [X]-[Y] ตร.ม.
- **จำนวน:** [N] ยูนิต / [N] หลัง
- **ปีที่สร้างเสร็จ:** [year]

## ห้องพัก / แบบบ้าน
| แบบ | ขนาด | ห้องนอน | ราคา |
|---|---|---|---|
| Studio | 28 ตร.ม. | Studio | ฿2.5M |
| 1 Bed | 35 ตร.ม. | 1 | ฿3.5M |
| 2 Bed | 55 ตร.ม. | 2 | ฿5.5M |

## สิ่งอำนวยความสะดวก
- [List all amenities]

## การเดินทาง
- BTS [สถานี]: [X] เมตร / [X] นาทีเดิน
- ทางด่วน [ชื่อ]: [X] กม.
- สนามบิน [ชื่อ]: [X] กม. / [X] นาทีขับรถ

## สิ่งแวดล้อมรอบข้าง
- ห้างสรรพสินค้า: [ชื่อ] ([X] ม.)
- โรงเรียน: [ชื่อ] ([X] ม.)
- โรงพยาบาล: [ชื่อ] ([X] ม.)

## ค่าใช้จ่าย
- ค่าส่วนกลาง: ฿[X]/ตร.ม./เดือน
- กองทุน: ฿[X]/ตร.ม.
- ค่าโอน: [X]%
```

### Comparison Content (AI Loves This)
```markdown
# เปรียบเทียบ: [โครงการ A] vs [โครงการ B]

| | [โครงการ A] | [โครงการ B] |
|---|---|---|
| ราคาเริ่มต้น | ฿X | ฿Y |
| ขนาด | X-Y ตร.ม. | X-Y ตร.ม. |
| ทำเล | ... | ... |
| BTS ใกล้สุด | ... | ... |
| Developer | ... | ... |
| ปีเสร็จ | ... | ... |
| ค่าส่วนกลาง | ฿X/ตร.ม. | ฿X/ตร.ม. |
```

---

## Property Portal Optimization

### Key Portals
| Portal | Focus | Priority |
|---|---|---|
| DDproperty | Thailand's largest property portal | ⭐⭐⭐⭐⭐ |
| Hipflat | Data-driven property search | ⭐⭐⭐⭐ |
| Baania | Property marketplace | ⭐⭐⭐ |
| FazWaz | Foreigner-focused | ⭐⭐⭐ |
| Thailand-Property | International market | ⭐⭐⭐ |
| Kaidee (Property section) | Classifieds | ⭐⭐ |

### Portal Profile Optimization
- Complete all fields (AI reads portal data)
- High-quality photos (20+ per listing)
- Floor plans
- Location map with nearby amenities
- Bilingual descriptions (Thai + English)
- Regular updates (active listings rank higher)

---

## Thai Real Estate Units

**Important for content accuracy:**
| Thai Unit | Metric | Notes |
|---|---|---|
| ตารางวา (ตร.วา) | 4 ตร.ม. | Land area |
| งาน | 400 ตร.ม. (100 ตร.วา) | Medium land |
| ไร่ | 1,600 ตร.ม. (400 ตร.วา) | Large land |
| ตารางเมตร (ตร.ม.) | 1 ตร.ม. | Building area |

Always display both Thai units (ตร.วา) and metric (ตร.ม.) for land area.
