# Beauty & Aesthetics — Domain Knowledge

**Last verified:** 2026-03-09
**Source:** Training data (May 2025 cutoff) — ⚠️ Run `/knowledge-updater --update beauty-aesthetics` for latest

---

## Industry Overview (Thailand)

### Market
- Thailand's aesthetic/beauty market is one of the fastest-growing in Southeast Asia
- Bangkok is a hub for medical tourism in aesthetics
- Key competition: Korean clinics expanding into Thailand, local chains scaling
- Social media (especially Instagram, TikTok, LINE) drives most patient acquisition

### Key Segments
| Segment | Examples |
|---|---|
| Injection clinics | Botox, filler, mesotherapy, PRP |
| Laser clinics | Skin rejuvenation, hair removal, tattoo removal |
| Surgical | Rhinoplasty, blepharoplasty, breast augmentation |
| Skin care | Acne treatment, skin whitening, anti-aging |
| Body contouring | CoolSculpting, liposuction, HIFU |
| Hair | Hair transplant, PRP for hair loss |

---

## Thai Regulations for Beauty/Aesthetics

### อย. (FDA) — เครื่องสำอาง & เครื่องมือแพทย์
- เครื่องสำอางต้องจดแจ้ง (Cosmetic Notification Number)
- เครื่องมือแพทย์ (เช่น laser, HIFU) ต้องได้รับอนุญาตนำเข้า
- ผลิตภัณฑ์ฉีด (filler, botox) ต้องได้รับการขึ้นทะเบียน
- ห้ามโฆษณาเครื่องสำอางเกินจริง

### ข้อห้ามเฉพาะสำหรับคลินิกความงาม
- ❌ ห้ามการันตีผลลัพธ์ ("ขาวขึ้น 100% ใน 1 ครั้ง")
- ❌ ห้ามใช้ภาพ Before/After ที่ตกแต่งด้วยแสง/โปรแกรม
- ❌ ห้ามอ้างอิงผลิตภัณฑ์ที่ไม่ได้รับ อย.
- ❌ ห้ามใช้ดารา/influencer โฆษณาหัตถการโดยไม่มี disclaimer
- ✅ สามารถแสดงราคาได้
- ✅ สามารถแสดงคุณวุฒิแพทย์ได้
- ✅ สามารถให้ข้อมูลทั่วไปเกี่ยวกับหัตถการได้

---

## Schema.org Markup

### Primary Types
```json
{
  "@context": "https://schema.org",
  "@type": "HealthAndBeautyBusiness",
  "additionalType": "MedicalBusiness",
  "name": "ชื่อคลินิก",
  "alternateName": "Clinic Name",
  "description": "คลินิกเสริมความงามครบวงจร โดยแพทย์ผู้เชี่ยวชาญ",
  "url": "https://example.com",
  "telephone": "+66-2-xxx-xxxx",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 ถ.สุขุมวิท",
    "addressLocality": "กรุงเทพมหานคร",
    "postalCode": "10110",
    "addressCountry": "TH"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "13.7563",
    "longitude": "100.5018"
  },
  "medicalSpecialty": ["Dermatology", "PlasticSurgery"],
  "availableService": [
    {
      "@type": "MedicalProcedure",
      "name": "Botulinum Toxin Injection",
      "alternateName": "ฉีดโบท็อกซ์",
      "procedureType": "NoninvasiveProcedure",
      "howPerformed": "Injection into targeted facial muscles",
      "preparation": "No special preparation needed",
      "followup": "Avoid lying down for 4 hours after treatment"
    },
    {
      "@type": "MedicalProcedure",
      "name": "Hyaluronic Acid Filler",
      "alternateName": "ฉีดฟิลเลอร์",
      "procedureType": "NoninvasiveProcedure"
    }
  ],
  "employee": [
    {
      "@type": "Physician",
      "name": "พญ. ชื่อ นามสกุล",
      "medicalSpecialty": "Dermatology",
      "qualifications": "วุฒิบัตร ตจวิทยา, American Board of Dermatology"
    }
  ],
  "priceRange": "฿฿-฿฿฿",
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.9",
    "reviewCount": "1250"
  },
  "sameAs": [
    "https://www.facebook.com/clinicname",
    "https://www.instagram.com/clinicname",
    "https://line.me/R/ti/p/@clinicid",
    "https://www.tiktok.com/@clinicname"
  ]
}
```

### Service Offers with Price
```json
{
  "@type": "Offer",
  "itemOffered": {
    "@type": "MedicalProcedure",
    "name": "ฉีดโบท็อกซ์ (Botox)",
    "description": "ลดริ้วรอยบนใบหน้า โดยแพทย์ผู้เชี่ยวชาญ"
  },
  "price": "3500",
  "priceCurrency": "THB",
  "priceSpecification": {
    "@type": "UnitPriceSpecification",
    "price": "3500",
    "priceCurrency": "THB",
    "unitText": "per area"
  },
  "availability": "https://schema.org/InStock"
}
```

---

## Thai Keywords — Beauty/Aesthetics

### High-Volume Keywords
| Keyword (Thai) | English | Intent |
|---|---|---|
| ฉีดโบท็อกซ์ ราคา | Botox price | Transactional |
| ฉีดฟิลเลอร์ ที่ไหนดี | Best filler clinic | Commercial |
| เลเซอร์หน้าใส ราคาเท่าไหร่ | Facial laser cost | Transactional |
| คลินิกความงาม ใกล้ฉัน | Beauty clinic near me | Local |
| รีวิว [ชื่อคลินิก] | [Clinic] review | Commercial |
| ศัลยกรรมจมูก ราคา | Rhinoplasty price | Transactional |
| หน้าเด็ก ทำยังไง | How to look younger | Informational |
| กำจัดขนถาวร | Permanent hair removal | Commercial |
| ร้อยไหม ราคา | Thread lift price | Transactional |
| ทำตาสองชั้น หมอเก่ง | Best double eyelid doctor | Commercial |

### Long-Tail Opportunities
- "[หัตถการ] เจ็บไหม" — Pain concern
- "[หัตถการ] ผลข้างเคียง" — Side effects
- "[หัตถการ] กี่วันหาย" — Recovery time
- "[หัตถการ] ห้ามทำอะไร" — Aftercare
- "Botox vs Filler ต่างกันยังไง" — Comparison

---

## Content Strategy for AI Citation

### Content Pillars
1. **Procedure Guides** — ข้อมูลหัตถการละเอียด (what, who, how, cost, recovery)
2. **Doctor Profiles** — คุณวุฒิ ประสบการณ์ ความเชี่ยวชาญ
3. **FAQ** — คำถามที่พบบ่อย (schema markup)
4. **Safety & Aftercare** — วิธีดูแลหลังทำ
5. **Price Transparency** — ราคาชัดเจน (AI loves citing specific prices)

### Content Template for Procedures
```markdown
# [ชื่อหัตถการ] — [English Name]

## [ชื่อหัตถการ] คืออะไร?
[2-3 ประโยค อธิบายชัดเจน]

## เหมาะกับใคร?
- [เกณฑ์ 1]
- [เกณฑ์ 2]
- [เกณฑ์ 3]

## ขั้นตอนการทำ
1. [ขั้นตอน 1]
2. [ขั้นตอน 2]
3. [ขั้นตอน 3]

## ระยะเวลา
- เวลาทำ: [X] นาที
- เห็นผล: [X] วัน/สัปดาห์
- ผลคงอยู่: [X] เดือน

## ราคา
- เริ่มต้น: ฿[price]
- ราคาเฉลี่ย: ฿[price]

## ผลข้างเคียงที่อาจเกิดขึ้น
- [ผลข้างเคียง 1] — [วิธีจัดการ]
- [ผลข้างเคียง 2] — [วิธีจัดการ]

## การดูแลหลังทำ
- [คำแนะนำ 1]
- [คำแนะนำ 2]

## คำถามที่พบบ่อย
**Q: เจ็บไหม?**
A: [คำตอบ]

**Q: ต้องพักฟื้นกี่วัน?**
A: [คำตอบ]

## แพทย์ผู้เชี่ยวชาญของเรา
[ชื่อ + คุณวุฒิ + ประสบการณ์]
```

---

## Social Proof Strategy

### Review Optimization for AI Citation
1. **Google Reviews** — ตอบทุกรีวิว, ใช้ keywords ในคำตอบ
2. **Facebook Reviews** — Link schema sameAs
3. **Wongnai** — Thai review platform, important for local SEO
4. **RealSelf** — International aesthetic review platform
5. **TripAdvisor** — For medical tourism segment

### Testimonial Schema
```json
{
  "@type": "Review",
  "reviewBody": "ฉีดฟิลเลอร์กับ พญ.ชื่อ ดูเป็นธรรมชาติมาก ไม่เจ็บเลย",
  "reviewRating": {
    "@type": "Rating",
    "ratingValue": "5"
  },
  "author": {
    "@type": "Person",
    "name": "คุณ A"
  },
  "datePublished": "2026-01-15"
}
```

---

## Competitive Differentiators for GEO

| Strategy | Why It Works for AI |
|---|---|
| Specific pricing on website | AI cites exact prices in responses |
| Doctor bio with credentials | AI trusts and cites named experts |
| FAQ page with schema | Direct answer source for AI |
| Before/After gallery (with consent) | Shows expertise signal |
| Video content | Multimodal AI can reference |
| Thai + English content | Cited in both language queries |
| Procedure comparison pages | AI loves structured comparisons |
