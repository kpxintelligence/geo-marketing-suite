# Medical & Wellness — Domain Knowledge

**Last verified:** 2026-03-09
**Source:** Training data (May 2025 cutoff) — ⚠️ Run `/knowledge-updater --regulations medical-wellness` to fetch latest

---

## Industry Overview (Thailand)

### Market Size
- Thailand is a top medical tourism destination in Asia
- Bangkok, Phuket, and Chiang Mai are key medical tourism hubs
- Key segments: hospitals, specialist clinics, beauty/aesthetic clinics, dental clinics, wellness/spa

### Key Players
- Private hospital chains: BDMS, Bumrungrad, Samitivej, Bangkok Hospital, Phyathai
- Aesthetic chains: Dermaster, Nida Esth', SLC, Aster Clinic, Romrawin
- Dental: BIDC, Bangkok Smile Dental, Thantakit

---

## Thai Regulatory Bodies

| หน่วยงาน (Thai) | English | หน้าที่ | Website |
|---|---|---|---|
| สำนักงานคณะกรรมการอาหารและยา (อย.) | Food and Drug Administration (FDA) | กำกับดูแลยา เครื่องมือแพทย์ เครื่องสำอาง อาหารเสริม | fda.moph.go.th |
| แพทยสภา | Medical Council of Thailand | กำกับดูแลจรรยาบรรณแพทย์ การโฆษณา | tmc.or.th |
| กระทรวงสาธารณสุข | Ministry of Public Health (MOPH) | นโยบายสาธารณสุขภาพรวม | moph.go.th |
| สภาการพยาบาล | Thailand Nursing and Midwifery Council | กำกับดูแลวิชาชีพพยาบาล | tnmc.or.th |
| ทันตแพทยสภา | The Dental Council of Thailand | กำกับดูแลวิชาชีพทันตแพทย์ | dentalcouncil.or.th |
| กรมสนับสนุนบริการสุขภาพ | Department of Health Service Support | ออกใบอนุญาตสถานพยาบาล | hss.moph.go.th |

---

## Advertising Regulations

### พ.ร.บ. สถานพยาบาล พ.ศ. 2541 (แก้ไขเพิ่มเติม)
- ห้ามโฆษณาสถานพยาบาลเว้นแต่ได้รับอนุญาต
- ห้ามโฆษณาเกินจริง หรือทำให้เข้าใจผิดในสาระสำคัญ
- โทษปรับ: 20,000 - 100,000 บาท และ/หรือจำคุก

### ข้อบังคับแพทยสภา ว่าด้วยการโฆษณา
- ห้ามแพทย์โฆษณาความสามารถของตนเอง
- ห้ามรับรองสรรพคุณยาหรือเครื่องมือแพทย์
- ห้ามใช้ภาพก่อน-หลัง (Before/After) ที่เกินจริง
- ต้องระบุเลขที่ใบอนุญาตสถานพยาบาล

### กฎหมายที่เกี่ยวข้องกับโฆษณาออนไลน์
- พ.ร.บ. คุ้มครองผู้บริโภค — ห้ามโฆษณาเป็นเท็จ
- พ.ร.บ. คอมพิวเตอร์ — ห้ามเผยแพร่ข้อมูลเท็จ
- ข้อบังคับ อย. — ผลิตภัณฑ์สุขภาพต้องมีเลข อย.
- ⚠️ ตรวจสอบกฎหมายล่าสุดกับ fda.moph.go.th

### Do's and Don'ts สำหรับ Content

**✅ ทำได้:**
- ให้ข้อมูลทั่วไปเกี่ยวกับโรค/อาการ (educational content)
- ระบุชื่อแพทย์ + คุณวุฒิ + เลขที่ใบอนุญาต
- แสดงราคาบริการ (price transparency)
- ใช้ testimonials ที่ได้รับความยินยอม
- แสดง certifications/accreditations (JCI, HA, etc.)

**❌ ห้ามทำ:**
- การันตีผลการรักษา ("หายขาด 100%")
- ใช้ภาพ Before/After ที่ตกแต่งหรือเกินจริง
- อ้างว่าเป็น "ที่แรก" "ที่เดียว" "ดีที่สุด" โดยไม่มีหลักฐาน
- โฆษณายาหรือเครื่องมือแพทย์โดยไม่ได้รับอนุญาต
- ใช้ influencer โปรโมทหัตถการทางการแพทย์โดยไม่มี disclaimer

---

## Schema.org Markup

### Primary Types
```json
{
  "@type": "MedicalBusiness",
  "additionalType": "http://www.wikidata.org/entity/Q4260475",
  "@context": "https://schema.org"
}
```

### Recommended Schema Types by Business

| ประเภท | Schema Type | Additional Types |
|---|---|---|
| โรงพยาบาล | `Hospital` | MedicalOrganization |
| คลินิกทั่วไป | `MedicalClinic` | MedicalBusiness |
| คลินิกเฉพาะทาง | `MedicalClinic` + `medicalSpecialty` | Physician |
| คลินิกความงาม | `HealthAndBeautyBusiness` | MedicalBusiness |
| คลินิกทันตกรรม | `Dentist` | MedicalBusiness |
| สปา/เวลเนส | `HealthAndBeautyBusiness` | DaySpa |

### Essential Properties

```json
{
  "@context": "https://schema.org",
  "@type": "MedicalClinic",
  "name": "ชื่อคลินิก",
  "alternateName": "Clinic Name (English)",
  "description": "รายละเอียดคลินิก",
  "url": "https://example.com",
  "telephone": "+66-2-xxx-xxxx",
  "email": "contact@example.com",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 ถนนสุขุมวิท",
    "addressLocality": "กรุงเทพมหานคร",
    "addressRegion": "กรุงเทพมหานคร",
    "postalCode": "10110",
    "addressCountry": "TH"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "13.7563",
    "longitude": "100.5018"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "09:00",
      "closes": "18:00"
    }
  ],
  "medicalSpecialty": ["Dermatology", "PlasticSurgery"],
  "availableService": [
    {
      "@type": "MedicalProcedure",
      "name": "Botulinum Toxin Injection",
      "alternateName": "ฉีดโบท็อกซ์"
    }
  ],
  "employee": [
    {
      "@type": "Physician",
      "name": "นพ. ชื่อ นามสกุล",
      "alternateName": "Dr. Name Surname",
      "medicalSpecialty": "Dermatology",
      "qualifications": "วุฒิบัตร ตจวิทยา"
    }
  ],
  "hasCredential": [
    {
      "@type": "EducationalOccupationalCredential",
      "credentialCategory": "Accreditation",
      "name": "HA (Hospital Accreditation)"
    }
  ],
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.8",
    "reviewCount": "250"
  },
  "priceRange": "฿฿฿",
  "currenciesAccepted": "THB",
  "paymentAccepted": "Cash, Credit Card, QR Payment",
  "image": "https://example.com/clinic-photo.jpg",
  "sameAs": [
    "https://www.facebook.com/clinicpage",
    "https://www.instagram.com/clinicpage",
    "https://line.me/R/ti/p/@clinicid"
  ]
}
```

### Medical FAQ Schema

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "โบท็อกซ์ปลอดภัยไหม?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "โบทูลินัมท็อกซิน (โบท็อกซ์) ที่ได้รับอนุมัติจาก อย. มีความปลอดภัยสูงเมื่อฉีดโดยแพทย์ผู้เชี่ยวชาญ ผลข้างเคียงที่พบบ่อยได้แก่ รอยแดงหรือบวมเล็กน้อยบริเวณที่ฉีด ซึ่งจะหายไปภายใน 1-2 วัน"
      }
    }
  ]
}
```

---

## E-E-A-T Requirements (YMYL)

Medical content is classified as **YMYL (Your Money or Your Life)** by Google — highest E-E-A-T standards apply.

### Experience
- Show real patient stories (with consent)
- Display years of operation
- Mention number of procedures performed
- Include doctor's clinical experience

### Expertise
- Author attribution on all medical content
- Doctor profiles with: medical school, board certifications, specialty training
- ใบอนุญาตประกอบวิชาชีพเวชกรรม number
- Published research or conference presentations

### Authoritativeness
- Hospital/clinic accreditations: JCI, HA, ISO
- Professional association memberships
- Awards and recognitions
- Media mentions and citations

### Trustworthiness
- Clear privacy policy (PDPA compliance)
- Contact information prominently displayed
- Physical address with map
- Transparent pricing
- Review aggregation from Google, Facebook
- Disclaimer on medical content

---

## AI Citation Patterns for Medical

### How AI Systems Cite Medical Content
1. **Prefer authoritative sources** — hospitals/clinics with accreditations cited more
2. **Structured content wins** — FAQ format, numbered lists, clear headings
3. **Bilingual advantage** — Thai + English content gets cited in both languages
4. **Specificity matters** — "Dr. X with 15 years experience in Y" vs "our expert team"
5. **Evidence-based claims** — cite studies, statistics, regulatory approvals

### Content Structure for AI Citation
```
## [Procedure/Condition Name]

### What is [Procedure]?
[2-3 sentence definition with medical terminology]

### Who is it for?
[Bullet points with specific criteria]

### How does it work?
[Step-by-step explanation]

### What are the risks?
[Honest, balanced list]

### What results can I expect?
[Realistic expectations, no guarantees]

### How much does it cost?
[Price range in THB]

### Our Doctor's Qualifications
[Specific credentials]
```

---

## Thai Medical Keywords (High Volume)

### Procedures (Thai)
- ฉีดโบท็อกซ์ (Botox injection)
- ฉีดฟิลเลอร์ (Filler injection)
- เลเซอร์หน้าใส (Facial laser)
- ศัลยกรรมจมูก (Rhinoplasty)
- ดูดไขมัน (Liposuction)
- ยกกระชับหน้า (Facelift)
- ทำตาสองชั้น (Double eyelid surgery)
- รักษาสิว (Acne treatment)
- กำจัดขน (Hair removal)
- ฟอกสีฟัน (Teeth whitening)
- จัดฟัน (Orthodontics/Braces)
- รากฟันเทียม (Dental implant)

### Search Intent Patterns
- "[procedure] ราคา" — Price intent (transactional)
- "[procedure] ที่ไหนดี" — Recommendation intent (commercial)
- "[procedure] อันตรายไหม" — Safety concern (informational)
- "[procedure] รีวิว" — Review intent (commercial)
- "คลินิก [specialty] ใกล้ฉัน" — Local intent
- "หมอ [specialty] เก่งๆ" — Doctor recommendation

---

## Accreditations & Certifications

| Certification | Full Name | Significance |
|---|---|---|
| JCI | Joint Commission International | สูงสุดระดับสากล — โรงพยาบาลชั้นนำ |
| HA | Hospital Accreditation (สถาบันรับรองคุณภาพสถานพยาบาล) | มาตรฐานไทย — required for many government programs |
| ISO 9001 | Quality Management System | มาตรฐานคุณภาพสากล |
| AACI | American Accreditation Commission International | มาตรฐานสากลอีกระดับ |
| GHA | Global Healthcare Accreditation | เน้น medical tourism |
