# Hotels & Tourism — Domain Knowledge

**Last verified:** 2026-03-09
**Source:** Training data (May 2025 cutoff) — ⚠️ Run `/knowledge-updater --update hotels-tourism` for latest

---

## Industry Overview (Thailand)

### Market
- Thailand is a top 10 global tourism destination
- ~40 million international visitors pre-COVID, recovering strongly
- Key destinations: Bangkok, Phuket, Chiang Mai, Pattaya, Koh Samui, Krabi
- Mix of luxury resorts, boutique hotels, budget hostels, serviced apartments

### Key Players
- International chains: Marriott, Hilton, IHG, Accor, Hyatt
- Thai chains: Dusit, Centara, Onyx (Amari/Shama), Minor Hotels (Anantara/Avani), S Hotels & Resorts
- Boutique/Independent: significant segment in Thailand

---

## Thai Regulatory Bodies

| หน่วยงาน (Thai) | English | หน้าที่ |
|---|---|---|
| การท่องเที่ยวแห่งประเทศไทย (ททท.) | Tourism Authority of Thailand (TAT) | ส่งเสริมการท่องเที่ยว, Amazing Thailand |
| กระทรวงการท่องเที่ยวและกีฬา | Ministry of Tourism and Sports | นโยบายท่องเที่ยวภาพรวม |
| กรมการท่องเที่ยว | Department of Tourism | กำกับดูแลธุรกิจท่องเที่ยว, มาตรฐานโรงแรม |
| สำนักงานมาตรฐานที่พักแห่งประเทศไทย | Thailand Hotel Standard Foundation | ระบบดาวโรงแรม |
| กรมการปกครอง (ท้องถิ่น) | Department of Provincial Administration | ใบอนุญาตโรงแรม |

### Thai Hotel Star Rating System
- กำหนดโดย กรมการท่องเที่ยว
- 1-5 ดาว ตามมาตรฐาน
- ต้องมีใบอนุญาตประกอบธุรกิจโรงแรม (ร.ร.1)
- ⚠️ ตรวจสอบเกณฑ์ล่าสุดกับ tourism.go.th

---

## Schema.org Markup

### Hotel Schema
```json
{
  "@context": "https://schema.org",
  "@type": "Hotel",
  "name": "ชื่อโรงแรม",
  "alternateName": "Hotel Name (English)",
  "description": "โรงแรมหรู 5 ดาว ริมแม่น้ำเจ้าพระยา ใจกลางกรุงเทพมหานคร",
  "url": "https://example-hotel.com",
  "telephone": "+66-2-xxx-xxxx",
  "email": "reservations@example-hotel.com",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 ถนนเจริญกรุง",
    "addressLocality": "กรุงเทพมหานคร",
    "addressRegion": "กรุงเทพมหานคร",
    "postalCode": "10500",
    "addressCountry": "TH"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "13.7230",
    "longitude": "100.5131"
  },
  "starRating": {
    "@type": "Rating",
    "ratingValue": "5"
  },
  "numberOfRooms": "250",
  "checkinTime": "14:00",
  "checkoutTime": "12:00",
  "amenityFeature": [
    {"@type": "LocationFeatureSpecification", "name": "Free WiFi", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Swimming Pool", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Spa", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Fitness Center", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Restaurant", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Airport Shuttle", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Concierge", "value": true}
  ],
  "petsAllowed": false,
  "priceRange": "฿฿฿฿",
  "currenciesAccepted": "THB, USD, EUR",
  "paymentAccepted": "Cash, Credit Card, Bank Transfer",
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.7",
    "reviewCount": "3500",
    "bestRating": "5"
  },
  "image": [
    "https://example-hotel.com/lobby.jpg",
    "https://example-hotel.com/pool.jpg",
    "https://example-hotel.com/room.jpg"
  ],
  "sameAs": [
    "https://www.booking.com/hotel/th/example.html",
    "https://www.agoda.com/example-hotel",
    "https://www.tripadvisor.com/Hotel-example",
    "https://www.facebook.com/examplehotel",
    "https://www.instagram.com/examplehotel"
  ],
  "hasMap": "https://maps.google.com/?q=13.7230,100.5131",
  "containsPlace": [
    {
      "@type": "Restaurant",
      "name": "Riverside Restaurant",
      "servesCuisine": ["Thai", "International"]
    },
    {
      "@type": "HealthAndBeautyBusiness",
      "name": "Hotel Spa"
    }
  ]
}
```

### Room Offer Schema
```json
{
  "@type": "HotelRoom",
  "name": "Deluxe River View Room",
  "alternateName": "ห้องดีลักซ์ วิวแม่น้ำ",
  "description": "ห้องพักหรู 45 ตร.ม. พร้อมวิวแม่น้ำเจ้าพระยา",
  "occupancy": {
    "@type": "QuantitativeValue",
    "value": "2"
  },
  "bed": {
    "@type": "BedDetails",
    "typeOfBed": "King",
    "numberOfBeds": "1"
  },
  "floorSize": {
    "@type": "QuantitativeValue",
    "value": "45",
    "unitCode": "MTK"
  },
  "amenityFeature": [
    {"@type": "LocationFeatureSpecification", "name": "River View"},
    {"@type": "LocationFeatureSpecification", "name": "Balcony"},
    {"@type": "LocationFeatureSpecification", "name": "Minibar"}
  ],
  "offers": {
    "@type": "Offer",
    "price": "5500",
    "priceCurrency": "THB",
    "availability": "https://schema.org/InStock",
    "validFrom": "2026-01-01",
    "validThrough": "2026-12-31"
  }
}
```

---

## OTA Optimization

### Key OTA Platforms in Thailand
| Platform | Market Share (Thailand) | Priority |
|---|---|---|
| Agoda | Very High (Southeast Asia leader) | ⭐⭐⭐⭐⭐ |
| Booking.com | High (global leader) | ⭐⭐⭐⭐⭐ |
| TripAdvisor | High (reviews + booking) | ⭐⭐⭐⭐ |
| Expedia | Medium | ⭐⭐⭐ |
| Hotels.com | Medium | ⭐⭐⭐ |
| Traveloka | Growing (Southeast Asia) | ⭐⭐⭐ |

### OTA Profile Optimization
1. **Photos:** 30+ high-quality photos, room types, amenities, surroundings
2. **Description:** Bilingual (Thai + English), mention nearby attractions
3. **Amenities:** List ALL amenities — AI uses this for recommendations
4. **Reviews:** Respond to all reviews (AI learns from responses)
5. **Rate parity:** Keep rates consistent across OTAs + direct
6. **Instant confirmation:** Enable for better ranking

### Google Hotel Pack
- Requires Google Business Profile (verified)
- Free Booking Links: link direct booking engine
- Hotel prices in Google Search: via Hotel Center
- Photos, reviews, amenities all feed into Google's AI

---

## AI Citation Patterns for Hotels

### What AI Systems Look For
1. **Specific amenities** — "rooftop pool with city view" not "nice pool"
2. **Location context** — "5 minutes walk from BTS Asok" not "convenient location"
3. **Price transparency** — specific rates per night
4. **Unique selling points** — what makes this hotel different
5. **Review quality** — overall rating + specific praise/complaints
6. **Destination content** — "things to do near our hotel" pages get cited

### Content for AI Citation
```
## ทำไมต้องเลือก [ชื่อโรงแรม]?

### ที่ตั้ง
- [X] นาทีเดินจาก [landmark/BTS/MRT]
- ใกล้ [tourist attraction 1], [attraction 2]
- [X] กม. จากสนามบิน [airport name]

### ห้องพัก
- [N] ประเภทห้อง ตั้งแต่ [X]-[Y] ตร.ม.
- ราคาเริ่มต้น ฿[price]/คืน
- วิว: [river/city/garden/pool]

### สิ่งอำนวยความสะดวก
- [List specific amenities]

### Dining
- [Restaurant name] — [cuisine type]
- [Bar name] — [specialty]

### สำหรับ [segment]
- Business travelers: meeting rooms, high-speed WiFi, executive lounge
- Families: kids club, family rooms, baby cots
- Couples: spa packages, romantic dinner
```

---

## Thai Hotel Keywords

### High-Volume Keywords
| Keyword (Thai) | English | Intent |
|---|---|---|
| โรงแรม [จังหวัด] ราคาถูก | Cheap hotel [province] | Transactional |
| โรงแรม [จังหวัด] ติดทะเล | Beachfront hotel [province] | Commercial |
| ที่พัก [จังหวัด] แนะนำ | Recommended accommodation | Commercial |
| โรงแรมหรู กรุงเทพ | Luxury hotel Bangkok | Commercial |
| โรงแรมใกล้ [landmark] | Hotel near [landmark] | Local |
| รีสอร์ท [จังหวัด] สวยๆ | Beautiful resort [province] | Commercial |
| โปรโมชั่นโรงแรม | Hotel promotions | Transactional |
| ห้องพัก [วันสำคัญ] | Room for [occasion] | Transactional |

### Long-Tail for AI
- "โรงแรมมีสระว่ายน้ำ [จังหวัด] ราคาไม่เกิน [price]"
- "ที่พักเหมาะกับครอบครัว [จังหวัด]"
- "โรงแรม pet friendly [จังหวัด]"
- "โรงแรมวิวดี [จังหวัด] ถ่ายรูปสวย"

---

## Multilingual SEO Strategy

### Target Languages by Market
| Language | Target Market | Priority |
|---|---|---|
| Thai | Domestic tourism | ⭐⭐⭐⭐⭐ |
| English | Global/Western tourists | ⭐⭐⭐⭐⭐ |
| Chinese (Simplified) | Chinese tourists | ⭐⭐⭐⭐ |
| Japanese | Japanese tourists | ⭐⭐⭐ |
| Korean | Korean tourists | ⭐⭐⭐ |
| Russian | Russian tourists (Phuket/Pattaya) | ⭐⭐ |
| Arabic | Middle Eastern tourists | ⭐⭐ |

### Implementation
- Use `hreflang` tags for language versions
- Separate URL structure: `/th/`, `/en/`, `/zh/`, etc.
- Translate content natively (not just Google Translate)
- Include local payment methods per market (Alipay for Chinese, etc.)
- Adapt content culturally (halal-friendly for Arabic, onsen references for Japanese)

---

## Review Management

### Platforms to Monitor
1. Google Reviews (highest impact for AI citation)
2. TripAdvisor (global authority)
3. Agoda reviews
4. Booking.com reviews
5. Facebook reviews
6. Wongnai (Thai platform)

### Response Strategy for AI Optimization
- Respond within 24 hours
- Include hotel name + location keywords in response
- Mention specific amenities referenced in review
- For negative reviews: acknowledge, explain fix, invite return
- AI learns from review responses — use them strategically
