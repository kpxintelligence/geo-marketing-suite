# GEO/SEO Knowledge Base: Thai Real Estate Industry
## Comprehensive Reference for AI Search Optimization & Structured Data

**Compiled:** March 2026
**Scope:** Thailand property market — condominiums, houses, townhouses, villas, land
**Purpose:** GEO (Generative Engine Optimization) and SEO strategy reference for real estate content targeting Thai and international audiences

---

## Table of Contents

1. [Thai Real Estate Regulations for Online Advertising](#1-thai-real-estate-regulations)
2. [Schema.org Markup for Real Estate](#2-schemaorg-markup)
3. [Thai Property Search Behavior & Platform Trends](#3-thai-property-search-behavior)
4. [AI Search Patterns for Property Queries](#4-ai-search-patterns)
5. [E-E-A-T for Real Estate Content](#5-e-e-a-t-requirements)
6. [Google Structured Data for Listings](#6-google-structured-data)
7. [Thai Regulatory Bodies](#7-thai-regulatory-bodies)
8. [Foreign Ownership Rules](#8-foreign-ownership-rules)
9. [Property Terminology (Thai/English)](#9-property-terminology)
10. [Local SEO for Developers & Agents](#10-local-seo)
11. [Property Listing Schema Details](#11-property-listing-schema)
12. [Market Data Sources & Citable Statistics](#12-market-data-sources)
13. [GEO Strategy Playbook](#13-geo-strategy-playbook)

---

## 1. Thai Real Estate Regulations for Online Advertising {#1-thai-real-estate-regulations}

### 1.1 Condominium Act (พ.ร.บ. อาคารชุด พ.ศ. 2522, amended 2551/2008)

**Key provisions affecting online content:**

- **Section 6:** A condominium must be registered with the Land Department (กรมที่ดิน). Online ads must reference registered project names.
- **Section 6/1 (2008 amendment):** Advertising condo units for sale before the project receives an EIA (Environmental Impact Assessment) approval is restricted for buildings over 80 units or 10,000 sq.m.
- **Section 17:** Prohibits selling condo units to foreigners beyond the 49% foreign ownership quota per building.
- **Section 19 bis:** Requires disclosure of common area fees (ค่าส่วนกลาง) and sinking fund (กองทุนสำรอง).
- **Advertising requirement:** All pre-sale advertisements must include the EIA license number (if applicable), project license number, and developer registration details.

**Content compliance checklist:**
- [ ] Include project registration number in listings
- [ ] State foreign ownership quota status if targeting international buyers
- [ ] Disclose common area fees
- [ ] Include EIA reference for projects >80 units
- [ ] Use registered project name (not marketing name alone)

### 1.2 Land Allocation Act (พ.ร.บ. การจัดสรรที่ดิน พ.ศ. 2543)

**Key provisions:**

- **Section 22:** Land allocation projects (housing estates, muubaan/หมู่บ้าน) must receive a land allocation permit before advertising for sale.
- **Section 24:** Advertisements must contain truthful information matching the permit application, including:
  - Number and size of plots
  - Public utilities provided (roads, water, electricity)
  - Common facilities (clubhouse, swimming pool, park)
- **Section 27:** Developers must complete infrastructure within the timeline stated in advertisements.
- **Section 36:** Buyer protection — if developer fails to deliver as advertised, buyers can cancel contracts.

**Content compliance checklist:**
- [ ] Reference land allocation permit number
- [ ] Match advertised facilities to permit documents
- [ ] Include accurate plot sizes (ตารางวา / sq. wah)
- [ ] State completion timeline

### 1.3 Consumer Protection Act (พ.ร.บ. คุ้มครองผู้บริโภค พ.ศ. 2522)

- **Section 22:** Advertising must not be false, exaggerated, or cause misunderstanding of the essential nature of goods or services.
- **Section 22 bis:** "Advertorials" and sponsored content must be clearly labeled.
- **Board Order No. 9/2558 (2015):** Specific rules for real estate advertising requiring:
  - Accurate renderings (actual vs. artist impression disclaimers)
  - Clear price disclaimers (starting price vs. actual unit price)
  - Mortgage example calculations must include disclaimers

### 1.4 Real Estate Development Business Act (พ.ร.บ. การดูแลผลประโยชน์ของคู่สัญญา พ.ศ. 2551)

- Escrow requirements for buyer deposits
- Affects how "book now" / "reserve" CTAs should be worded online

### 1.5 PDPA (พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562) — Effective June 2022

- Lead capture forms on real estate websites must include consent checkboxes
- Cookie banners required on property listing sites
- Contact information collected for property inquiries requires lawful basis
- Retargeting pixels need explicit consent

---

## 2. Schema.org Markup for Real Estate {#2-schemaorg-markup}

### 2.1 RealEstateListing

**Type hierarchy:** `Thing > CreativeWork > WebPage > RealEstateListing`

**Key properties:**

| Property | Type | Description |
|----------|------|-------------|
| `datePosted` | Date | When the listing was published |
| `leaseLength` | Duration/QuantitativeValue | Lease duration for rentals |
| `name` | Text | Listing title |
| `description` | Text | Full listing description |
| `url` | URL | Canonical listing URL |
| `image` | ImageObject/URL | Property photos |
| `offers` | Offer | Price information |

**JSON-LD Example — Condo Listing:**

```json
{
  "@context": "https://schema.org",
  "@type": "RealEstateListing",
  "name": "Luxury 2-Bedroom Condo at Sukhumvit 24 - คอนโดหรู สุขุมวิท 24",
  "description": "Brand new 2-bedroom condominium near BTS Phrom Phong...",
  "datePosted": "2026-03-01",
  "url": "https://example.com/listings/sukhumvit-24-condo",
  "image": [
    "https://example.com/images/unit-01.jpg",
    "https://example.com/images/unit-02.jpg"
  ],
  "offers": {
    "@type": "Offer",
    "price": "12500000",
    "priceCurrency": "THB",
    "availability": "https://schema.org/InStock",
    "validFrom": "2026-03-01"
  },
  "about": {
    "@type": "Apartment",
    "name": "Unit 24-1501",
    "numberOfRooms": 2,
    "numberOfBathroomsTotal": 2,
    "floorSize": {
      "@type": "QuantitativeValue",
      "value": 65,
      "unitCode": "MTK"
    },
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "123 Sukhumvit Soi 24",
      "addressLocality": "Khlong Toei",
      "addressRegion": "Bangkok",
      "postalCode": "10110",
      "addressCountry": "TH"
    },
    "geo": {
      "@type": "GeoCoordinates",
      "latitude": 13.7220,
      "longitude": 100.5690
    },
    "amenityFeature": [
      {"@type": "LocationFeatureSpecification", "name": "Swimming Pool", "value": true},
      {"@type": "LocationFeatureSpecification", "name": "Gym", "value": true},
      {"@type": "LocationFeatureSpecification", "name": "BTS Phrom Phong 300m", "value": true}
    ],
    "petsAllowed": false,
    "yearBuilt": 2025,
    "floorLevel": "15",
    "numberOfBedrooms": 2
  }
}
```

### 2.2 Apartment

**Type hierarchy:** `Thing > Place > Accommodation > Apartment`

**Key properties:**

| Property | Type | Required/Recommended |
|----------|------|---------------------|
| `numberOfRooms` | Number/QuantitativeValue | Recommended |
| `numberOfBedrooms` | Number | Recommended |
| `numberOfBathroomsTotal` | Integer | Recommended |
| `floorSize` | QuantitativeValue | Recommended |
| `floorLevel` | Text | Recommended |
| `occupancy` | QuantitativeValue | Optional |
| `petsAllowed` | Boolean/Text | Optional |
| `yearBuilt` | Number | Recommended |
| `amenityFeature` | LocationFeatureSpecification | Recommended |
| `permittedUsage` | Text | Optional |
| `tourBookingPage` | URL | Optional |
| `numberOfFullBathrooms` | Number | Optional |
| `numberOfPartialBathrooms` | Number | Optional |

### 2.3 House

**Type hierarchy:** `Thing > Place > Accommodation > House`

**Additional sub-types relevant to Thai market:**
- `SingleFamilyResidence` — บ้านเดี่ยว
- No official "Townhouse" type; use `House` with `additionalType`

**Key properties (same as Accommodation plus):**

| Property | Type | Notes |
|----------|------|-------|
| `numberOfRooms` | Number | Total rooms |
| `numberOfBedrooms` | Number | Bedrooms only |
| `floorSize` | QuantitativeValue | Usable area |
| `lotSize` | QuantitativeValue | Land area — critical for Thai houses |
| `yearBuilt` | Number | Construction year |
| `numberOfBathroomsTotal` | Integer | Total bathrooms |

**JSON-LD Example — Thai House (บ้านเดี่ยว):**

```json
{
  "@context": "https://schema.org",
  "@type": "SingleFamilyResidence",
  "name": "บ้านเดี่ยว 3 ชั้น โครงการ XYZ รังสิต",
  "description": "3-storey detached house in XYZ Village, Rangsit...",
  "numberOfBedrooms": 4,
  "numberOfBathroomsTotal": 3,
  "floorSize": {
    "@type": "QuantitativeValue",
    "value": 280,
    "unitCode": "MTK"
  },
  "lotSize": {
    "@type": "QuantitativeValue",
    "value": 60,
    "unitText": "ตารางวา (sq.wah)",
    "unitCode": "MTK",
    "description": "60 ตร.ว. (240 sq.m.)"
  },
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Khlong Luang",
    "addressRegion": "Pathum Thani",
    "postalCode": "12120",
    "addressCountry": "TH"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 14.0651,
    "longitude": 100.6042
  }
}
```

### 2.4 RealEstateAgent

**Type hierarchy:** `Thing > Organization > LocalBusiness > RealEstateAgent`

**Key properties:**

| Property | Type | Notes |
|----------|------|-------|
| `name` | Text | Agency name |
| `description` | Text | About the agency |
| `url` | URL | Website |
| `telephone` | Text | Contact number |
| `email` | Text | Email |
| `address` | PostalAddress | Office address |
| `geo` | GeoCoordinates | Office location |
| `areaServed` | Place/Text | Service areas |
| `openingHours` | Text | Business hours |
| `aggregateRating` | AggregateRating | Reviews |
| `review` | Review | Individual reviews |
| `image` | ImageObject | Logo/photos |
| `sameAs` | URL | Social profiles |
| `hasOfferCatalog` | OfferCatalog | Listed properties |
| `knowsLanguage` | Language/Text | Important for international agents |
| `slogan` | Text | Company tagline |

**JSON-LD Example — Thai Real Estate Agency:**

```json
{
  "@context": "https://schema.org",
  "@type": "RealEstateAgent",
  "name": "Bangkok Realty Co., Ltd.",
  "alternateName": "บริษัท บางกอก เรียลตี้ จำกัด",
  "description": "Licensed real estate agency specializing in Bangkok condominiums and luxury villas...",
  "url": "https://bangkokrealty.example.com",
  "telephone": "+66-2-XXX-XXXX",
  "email": "info@bangkokrealty.example.com",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 Silom Road",
    "addressLocality": "Bang Rak",
    "addressRegion": "Bangkok",
    "postalCode": "10500",
    "addressCountry": "TH"
  },
  "areaServed": [
    {"@type": "City", "name": "Bangkok"},
    {"@type": "City", "name": "Pattaya"},
    {"@type": "City", "name": "Phuket"}
  ],
  "knowsLanguage": ["th", "en", "zh"],
  "openingHoursSpecification": {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
    "opens": "09:00",
    "closes": "18:00"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.7",
    "reviewCount": "156"
  },
  "sameAs": [
    "https://www.facebook.com/bangkokrealty",
    "https://line.me/ti/p/@bangkokrealty"
  ]
}
```

---

## 3. Thai Property Search Behavior & Platform Trends {#3-thai-property-search-behavior}

### 3.1 Major Property Portals

| Platform | URL | Focus | Monthly Traffic (est.) |
|----------|-----|-------|----------------------|
| **DDproperty** | ddproperty.com | Largest portal; new & resale | 4-6M visits/mo |
| **Hipflat** | hipflat.co.th | Data-driven; price analytics | 1-2M visits/mo |
| **Baania** | baania.com | Price index; market intelligence | 500K-1M visits/mo |
| **Thailand Property** | thailand-property.com | Foreigner-focused | 300-500K visits/mo |
| **FazWaz** | fazwaz.com | International buyers; English | 500K-1M visits/mo |
| **Dot Property** | dotproperty.co.th | SE Asia network | 300-500K visits/mo |
| **Prakard** | prakard.com | Classifieds; C2C | Variable |
| **Kaidee** | kaidee.com | General classifieds with property | Variable |

### 3.2 Search Behavior Patterns

**Thai-language queries (70-75% of domestic searches):**
- `คอนโด ใกล้ BTS [station name]` — "condo near BTS [station]"
- `บ้านเดี่ยว [district/province] ราคาไม่เกิน X ล้าน` — "detached house under X million"
- `ทาวน์โฮม [location] ราคาถูก` — "affordable townhouse [location]"
- `เช่าคอนโด [area] เดือนละ [price]` — "rent condo monthly [price]"
- `รีวิว [project name]` — project reviews (very common before purchase)
- `ผ่อนคอนโด เดือนละเท่าไหร่` — "how much is monthly condo payment"

**English-language queries (international buyers, expats):**
- `buy condo bangkok foreigner`
- `best areas to buy property phuket`
- `thailand condo foreign ownership rules`
- `bangkok luxury condo sukhumvit for sale`
- `pattaya beachfront villa`
- `chiang mai house for rent long term`

**Search volume peaks:**
- January-March: Post-holiday purchase decisions
- September-November: Pre-transfer season, year-end promotions
- Developer launch events create micro-spikes

### 3.3 Platform-Specific SEO Insights

**DDproperty:**
- Strong domain authority; often ranks #1-3 for property queries
- Agent profiles rank well — claim and optimize them
- "Market Insight" section is heavily cited by AI engines
- Structured listing data feeds into Google rich results

**Hipflat:**
- Price history graphs are frequently cited in AI answers
- Neighborhood comparison data is authoritative
- Good for earning citations via data-backed content

**Baania:**
- Real estate price index (ดัชนีราคาอสังหาริมทรัพย์) is widely cited
- Bank of Thailand and REIC reference similar data
- Statistical content earns high E-E-A-T signals

---

## 4. AI Search Patterns for Property Queries {#4-ai-search-patterns}

### 4.1 How AI Engines Process Real Estate Queries

**Query types that trigger AI-generated answers:**

1. **Comparison queries:** "Which is better for investment, Sukhumvit or Sathorn condo?"
2. **How-to queries:** "How can a foreigner buy property in Thailand?"
3. **Best-of queries:** "Best condos near BTS Asok under 5 million baht"
4. **Regulatory queries:** "Foreign condo ownership limit Thailand"
5. **Market analysis:** "Is Bangkok real estate a good investment in 2026?"

### 4.2 GEO Optimization for AI Answers

**Content structure that AI engines prefer to cite:**

1. **Definitive statements with data:** "The foreign ownership quota in Thai condominiums is capped at 49% of total sellable area per building, as stipulated in Section 19 of the Condominium Act B.E. 2522."

2. **Structured comparisons:**
   ```
   | Feature | Condo | Townhouse | Detached House |
   |---------|-------|-----------|----------------|
   | Foreign ownership | Yes (49% quota) | No (land required) | No (land required) |
   | Typical price/sqm Bangkok | 80K-250K THB | 40K-80K THB | 30K-60K THB |
   ```

3. **Step-by-step processes:** Numbered buying guides for Thai and foreign buyers

4. **FAQ format with concise answers:** Direct question-answer pairs

### 4.3 Citation Earning Strategies

- **Be the primary source:** Create original market research with specific data points
- **Use structured data:** Schema markup helps AI engines understand entity relationships
- **Bilingual content:** Thai + English side-by-side earns citations for both language queries
- **Update frequency:** Quarterly market reports signal freshness
- **Expert attribution:** Name the analyst, their credentials (license number if applicable)
- **Cite government sources:** Reference กรมที่ดิน and REIC data with links

---

## 5. E-E-A-T Requirements for Real Estate Content {#5-e-e-a-t-requirements}

### 5.1 YMYL Classification

Real estate content is classified as **YMYL (Your Money or Your Life)** by Google because:
- Large financial transactions (property purchases)
- Legal implications (ownership rights, contracts)
- Consumer protection concerns

This means **higher E-E-A-T standards apply.**

### 5.2 Experience Signals

- **First-person accounts:** "We visited 15 condos in Sukhumvit before recommending..."
- **Photo evidence:** Original photos, not stock images
- **Transaction evidence:** "Our agency has completed 200+ transactions in Phuket since 2018"
- **Client testimonials:** With names, photos (with consent), and specific details
- **Video walkthroughs:** Property tours with agent commentary

### 5.3 Expertise Signals

- **Author bios:** Include real estate license numbers, certifications
- **Professional credentials:**
  - Licensed broker (นายหน้าอสังหาริมทรัพย์) registration
  - Thailand Real Estate Business School (TREBS) certification
  - Valuers Association of Thailand membership
- **Topical authority:** Consistent coverage of specific market segments
- **Technical accuracy:** Correct use of legal terminology, accurate regulatory references

### 5.4 Authoritativeness Signals

- **Backlinks from:** DDproperty, Hipflat, Baania, The Nation, Bangkok Post, Thaiger
- **Cited by:** Industry reports, government publications
- **Industry associations:** Thai Real Estate Association (สมาคมอสังหาริมทรัพย์ไทย), FIABCI Thailand
- **Awards/recognition:** SET Awards, PropertyGuru Awards

### 5.5 Trustworthiness Signals

- **Accurate pricing:** Regular updates, "last updated" dates
- **Disclaimer transparency:** "Starting price" vs "actual unit price"
- **License display:** Business registration number, TAT license for resort properties
- **Secure website:** HTTPS, privacy policy, PDPA compliance
- **Contact information:** Physical address, Thai phone number, LINE OA

---

## 6. Google Structured Data for Real Estate Listings {#6-google-structured-data}

### 6.1 Supported Rich Results

| Feature | Schema Type | Status |
|---------|-------------|--------|
| Product rich results | RealEstateListing + Offer | Supported |
| Local business | RealEstateAgent | Supported |
| FAQ | FAQPage | Supported |
| Breadcrumb | BreadcrumbList | Supported |
| Review snippet | AggregateRating | Supported |
| Video | VideoObject | Supported |
| Image | ImageObject | Supported |
| HowTo | HowTo | Supported (buying guides) |

### 6.2 Complete Listing Schema with All Properties

```json
{
  "@context": "https://schema.org",
  "@type": "RealEstateListing",
  "name": "คอนโด 2 ห้องนอน ศุภาลัย ลอฟท์ สาทร-ราชพฤกษ์",
  "alternateName": "Supalai Loft Sathorn-Ratchapruek 2BR Condo",
  "datePosted": "2026-03-01",
  "description": "Fully furnished 2-bedroom condo, 58 sqm, 15th floor, river view...",
  "url": "https://example.com/listing/supalai-loft-2br",
  "mainEntityOfPage": "https://example.com/listing/supalai-loft-2br",
  "image": [
    {
      "@type": "ImageObject",
      "url": "https://example.com/img/unit-main.jpg",
      "width": 1200,
      "height": 800,
      "caption": "Living room with river view"
    }
  ],
  "video": {
    "@type": "VideoObject",
    "name": "Unit Walkthrough Tour",
    "thumbnailUrl": "https://example.com/img/video-thumb.jpg",
    "uploadDate": "2026-02-28",
    "contentUrl": "https://example.com/video/tour.mp4"
  },
  "offers": {
    "@type": "Offer",
    "price": "5900000",
    "priceCurrency": "THB",
    "priceValidUntil": "2026-06-30",
    "availability": "https://schema.org/InStock",
    "url": "https://example.com/listing/supalai-loft-2br",
    "seller": {
      "@type": "RealEstateAgent",
      "name": "Bangkok Premier Properties"
    }
  },
  "about": {
    "@type": "Apartment",
    "name": "Supalai Loft Sathorn-Ratchapruek Unit 1501",
    "numberOfRooms": 4,
    "numberOfBedrooms": 2,
    "numberOfBathroomsTotal": 2,
    "floorSize": {
      "@type": "QuantitativeValue",
      "value": 58,
      "unitCode": "MTK",
      "unitText": "sq.m."
    },
    "floorLevel": "15",
    "yearBuilt": 2024,
    "petsAllowed": false,
    "tourBookingPage": "https://example.com/book-viewing/supalai-loft-1501",
    "amenityFeature": [
      {"@type": "LocationFeatureSpecification", "name": "สระว่ายน้ำ (Swimming Pool)", "value": true},
      {"@type": "LocationFeatureSpecification", "name": "ฟิตเนส (Fitness)", "value": true},
      {"@type": "LocationFeatureSpecification", "name": "ที่จอดรถ (Parking)", "value": true},
      {"@type": "LocationFeatureSpecification", "name": "รปภ. 24 ชม. (24hr Security)", "value": true}
    ],
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "333 ถ.ราชพฤกษ์",
      "addressLocality": "บางพลัด",
      "addressRegion": "กรุงเทพมหานคร",
      "postalCode": "10700",
      "addressCountry": "TH"
    },
    "geo": {
      "@type": "GeoCoordinates",
      "latitude": 13.7663,
      "longitude": 100.4878
    },
    "additionalProperty": [
      {
        "@type": "PropertyValue",
        "name": "Common Area Fee",
        "value": "45 THB/sq.m./month"
      },
      {
        "@type": "PropertyValue",
        "name": "Foreign Quota",
        "value": "Available"
      },
      {
        "@type": "PropertyValue",
        "name": "Nearest BTS",
        "value": "BTS Bang Wa (1.2 km)"
      }
    ]
  }
}
```

### 6.3 BreadcrumbList for Property Sites

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://example.com/"},
    {"@type": "ListItem", "position": 2, "name": "Bangkok Condos", "item": "https://example.com/bangkok/condos/"},
    {"@type": "ListItem", "position": 3, "name": "Sathorn", "item": "https://example.com/bangkok/condos/sathorn/"},
    {"@type": "ListItem", "position": 4, "name": "Supalai Loft 2BR"}
  ]
}
```

### 6.4 FAQPage Schema for Property Content

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can a foreigner buy a condo in Thailand?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. Under the Condominium Act B.E. 2522 (1979), foreigners can own condominium units in freehold, provided the total foreign-owned area in the building does not exceed 49% of the total sellable area. The buyer must transfer funds from abroad in foreign currency and obtain a Foreign Exchange Transaction Form (FETF/Thor.Tor.3) from a Thai bank."
      }
    },
    {
      "@type": "Question",
      "name": "What is ค่าส่วนกลาง (common area fee)?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "ค่าส่วนกลาง is the monthly maintenance fee paid by condo owners for building upkeep, security, common facilities (pool, gym, lobby), and management. Typical rates in Bangkok range from 35-80 THB per square meter per month, depending on the project grade."
      }
    }
  ]
}
```

---

## 7. Thai Regulatory Bodies {#7-thai-regulatory-bodies}

### 7.1 กรมที่ดิน (Department of Lands)

- **Authority:** Land title registration, condominium registration, ownership transfers
- **Website:** dol.go.th
- **Key functions for content:**
  - Title deed verification (โฉนดที่ดิน / Chanote)
  - Transfer fee schedules (usually 2% of appraised value)
  - Foreign ownership registration
  - Land title types hierarchy:
    1. **โฉนดที่ดิน (Chanote / Nor Sor 4 Jor)** — Full title, most secure
    2. **น.ส.3 ก. (Nor Sor 3 Gor)** — Confirmed certificate of use
    3. **น.ส.3 (Nor Sor 3)** — Certificate of use (less secure)
    4. **ส.ค.1 (Sor Kor 1)** — Possessory claim only

### 7.2 สำนักงานคณะกรรมการคุ้มครองผู้บริโภค (OCPB — Office of the Consumer Protection Board)

- **Authority:** Consumer complaints, advertising regulation enforcement
- **Website:** ocpb.go.th
- **Key functions:**
  - Investigates misleading real estate ads
  - Issues orders to halt deceptive advertising
  - Handles buyer complaints against developers
  - Publishes consumer warnings about fraudulent projects

### 7.3 Other Relevant Bodies

| Body | Thai Name | Role |
|------|-----------|------|
| Real Estate Information Center (REIC) | ศูนย์ข้อมูลอสังหาริมทรัพย์ | Market data, price indices |
| Bank of Thailand | ธนาคารแห่งประเทศไทย | LTV regulations, mortgage rules |
| Securities and Exchange Commission | ก.ล.ต. | REITs, property funds regulation |
| Revenue Department | กรมสรรพากร | Transfer taxes, SBT, stamp duty |
| Board of Investment | สำนักงานคณะกรรมการส่งเสริมการลงทุน (BOI) | Foreign investment incentives |
| Environmental Impact Assessment | สำนักงานนโยบายและแผนทรัพยากรธรรมชาติฯ | EIA for large projects |

### 7.4 Transfer Fees & Taxes (Essential Content for GEO)

| Fee | Rate | Paid By |
|-----|------|---------|
| Transfer fee | 2% of appraised value | Usually split 50/50 |
| Withholding tax | Progressive scale (individual) / 1% (company) | Seller |
| Specific Business Tax (SBT) | 3.3% (if owned < 5 years) | Seller |
| Stamp duty | 0.5% (if exempt from SBT) | Seller |
| Common area fund | Per project | Buyer |
| Sinking fund | Per project (one-time) | Buyer |
| Meter installation | ~15,000-30,000 THB | Buyer |

---

## 8. Foreign Ownership Rules {#8-foreign-ownership-rules}

### 8.1 Condominium Ownership (Freehold)

**Legal basis:** Condominium Act B.E. 2522, Section 19

**Requirements:**
1. Building must have foreign quota available (max 49% of total area)
2. Purchase funds must be transferred from overseas in foreign currency
3. Must obtain Foreign Exchange Transaction Form (FETF / Thor.Tor.3 / ท.ท.3) from receiving Thai bank
4. Minimum transfer amount must equal or exceed purchase price
5. No minimum investment amount required

**Content accuracy points:**
- "49% quota" refers to **total sellable area**, not number of units
- Some buildings may have exhausted their foreign quota
- "Freehold" is the correct term; foreigners get full ownership of the unit
- Common areas are co-owned proportionally
- No restrictions on resale to other foreigners (within quota)

### 8.2 Landed Property (Houses, Land, Villas)

**Foreigners CANNOT own land in Thailand**, with very limited exceptions:
- BOI-promoted investment (min. 40M THB, specific conditions)
- Industrial Estate Authority land

**Workaround structures (describe with appropriate caveats):**

| Structure | Description | Risk Level |
|-----------|-------------|------------|
| Thai company | Foreign minority shareholder in Thai Co Ltd that owns land | High risk; BOL/Land Dept crackdown |
| Leasehold | 30-year lease, renewable (but renewal not guaranteed) | Moderate; widely used |
| Usufruct (สิทธิเก็บกิน) | Lifetime right to use/profit from land | Moderate |
| Superficies (สิทธิเหนือพื้นดิน) | Right to own building on leased land | Lower risk |
| Thai spouse | Land in Thai spouse's name | Personal risk |

**Important disclaimer for content:** Always note that nominee structures (using Thai company as a shell to hold land) are **illegal** under the Land Code and Foreign Business Act. Content should not promote or endorse this practice.

### 8.3 Long-Stay Visa & Property

- **Thailand Elite Visa:** 5-20 year membership, no property purchase required
- **Retirement Visa (O-A):** 800K THB in bank or 65K THB/month income; no property link
- **No "golden visa" tied to property purchase** (as of early 2026; proposals have been discussed)

---

## 9. Property Terminology (Thai/English) {#9-property-terminology}

### 9.1 Property Types

| Thai | Transliteration | English | Description |
|------|----------------|---------|-------------|
| คอนโดมิเนียม / คอนโด | khon-do-mi-niam / khon-do | Condominium / Condo | Multi-unit building, individual ownership |
| บ้านเดี่ยว | baan diao | Detached house | Single-family home on own plot |
| ทาวน์โฮม / ทาวน์เฮ้าส์ | thao-hom / thao-hao | Townhouse / Townhome | Row house, shared walls |
| บ้านแฝด | baan faet | Semi-detached / Twin house | Two units sharing one wall |
| อาคารพาณิชย์ | aa-khaan phaa-nit | Commercial building / Shophouse | Multi-story, commercial ground floor |
| วิลล่า | win-laa | Villa | Luxury standalone, often resort-style |
| เพนท์เฮ้าส์ | phen-hao | Penthouse | Top-floor luxury unit |
| สตูดิโอ | sa-tu-di-o | Studio | Single-room unit |
| ดูเพล็กซ์ | du-phlek | Duplex | Two-story unit within building |
| ที่ดินเปล่า | thi-din plao | Vacant land | Undeveloped land plot |
| อพาร์ทเม้นท์ | a-phat-men | Apartment | Rental building (single owner) |

### 9.2 Key Real Estate Terms

| Thai | English | Context |
|------|---------|---------|
| ตารางเมตร (ตร.ม.) | Square meter (sq.m.) | Unit area |
| ตารางวา (ตร.ว.) | Square wah | Land area (1 sq.wah = 4 sq.m.) |
| ไร่ | Rai | Land area (1 rai = 400 sq.m.) |
| งาน | Ngan | Land area (1 ngan = 100 sq.m.) |
| โฉนดที่ดิน | Chanote | Full land title deed |
| กรรมสิทธิ์ | Ownership right | Freehold ownership |
| สิทธิการเช่า | Leasehold | Lease rights |
| ค่าส่วนกลาง | Common area fee / CAM | Monthly maintenance |
| กองทุนสำรอง | Sinking fund | One-time reserve fund |
| ค่าโอน | Transfer fee | Ownership transfer fee |
| จดจำนอง | Mortgage registration | |
| ดาวน์ | Down payment | Usually 10-20% |
| ผ่อนดาวน์ | Installment down payment | Pre-construction payments |
| ห้องมุม | Corner unit | Premium position |
| วิวแม่น้ำ | River view | |
| ชั้นสูง | High floor | |
| ตกแต่งครบ | Fully furnished | |
| พร้อมอยู่ | Ready to move in | |
| ใกล้ BTS/MRT | Near BTS/MRT | Transit proximity |
| นิติบุคคล | Juristic person | Condo management body |
| เจ้าของขายเอง | For sale by owner | |
| นายหน้า | Agent / Broker | |

### 9.3 Unit Conversions (Essential for Content)

| Thai Unit | Metric | Imperial |
|-----------|--------|----------|
| 1 ตารางวา (sq.wah) | 4 sq.m. | 43.06 sq.ft. |
| 1 งาน (ngan) | 100 sq.m. | 1,076.39 sq.ft. |
| 1 ไร่ (rai) | 1,600 sq.m. | 0.395 acres |

---

## 10. Local SEO for Real Estate Developers & Agents {#10-local-seo}

### 10.1 Google Business Profile Optimization

**Essential fields:**

1. **Primary category:** `Real estate agent` or `Real estate developer` or `Property management company`
2. **Secondary categories:** `Condominium complex`, `Real estate rental agency`
3. **Business name:** Use registered Thai company name + English name
4. **Description:** Include service areas, property types, languages spoken
5. **Attributes:**
   - Languages spoken (Thai, English, Chinese, Russian)
   - Online appointments
   - Wheelchair accessible
6. **Photos:** Office exterior, team, sample properties, awards
7. **Posts:** New listings, market updates, open house events
8. **Q&A:** Proactively seed with common questions

### 10.2 Local SEO Content Strategy

**Location pages structure:**
```
/bangkok/condos/
/bangkok/condos/sukhumvit/
/bangkok/condos/sukhumvit/asoke/
/phuket/villas/
/phuket/villas/kamala/
/chiang-mai/houses/
```

**Each location page should include:**
- Area overview with original content (not generic)
- Average price per sq.m. data
- Transportation options (BTS/MRT stations, airports, highways)
- Nearby amenities (schools, hospitals, shopping)
- Lifestyle description
- Embedded Google Map
- Featured listings in that area
- Link to Google Business Profile

### 10.3 Key Local Keywords Structure

**Template:** `[property type] [location] [qualifier]`

**Examples:**
- `คอนโดใกล้ BTS อโศก ราคาไม่เกิน 5 ล้าน`
- `บ้านเดี่ยว บางนา ใหม่ 2026`
- `ทาวน์โฮม รังสิต ราคาถูก`
- `condo for sale sukhumvit under 5 million`
- `luxury villa phuket sea view`
- `house for rent chiang mai long term`

### 10.4 NAP Consistency

- **NAP = Name, Address, Phone** — must be identical across:
  - Website footer and contact page
  - Google Business Profile
  - DDproperty agent profile
  - Facebook page
  - LINE Official Account
  - Thai Yellow Pages (smp.co.th)
  - Longdo Map listing

### 10.5 Review Generation Strategy

- Request reviews after successful property transfers
- Include Google review link in post-closing email
- Respond to all reviews (positive and negative) in Thai and English
- Feature review schema on website with `AggregateRating`

---

## 11. Property Listing Schema — Detailed Properties {#11-property-listing-schema}

### 11.1 Price Markup

```json
{
  "@type": "Offer",
  "price": "8500000",
  "priceCurrency": "THB",
  "priceValidUntil": "2026-06-30",
  "availability": "https://schema.org/InStock",
  "itemCondition": "https://schema.org/NewCondition",
  "priceSpecification": {
    "@type": "UnitPriceSpecification",
    "price": "130000",
    "priceCurrency": "THB",
    "unitText": "per sq.m.",
    "referenceQuantity": {
      "@type": "QuantitativeValue",
      "value": 1,
      "unitCode": "MTK"
    }
  }
}
```

### 11.2 Room Details

```json
{
  "numberOfRooms": {
    "@type": "QuantitativeValue",
    "value": 5,
    "unitText": "rooms"
  },
  "numberOfBedrooms": 2,
  "numberOfBathroomsTotal": 2,
  "numberOfFullBathrooms": 2,
  "numberOfPartialBathrooms": 0
}
```

### 11.3 Floor Size & Lot Size

```json
{
  "floorSize": {
    "@type": "QuantitativeValue",
    "value": 65,
    "unitCode": "MTK",
    "unitText": "sq.m."
  },
  "lotSize": {
    "@type": "QuantitativeValue",
    "value": 50,
    "unitText": "ตร.ว. (sq.wah)",
    "description": "50 sq.wah = 200 sq.m."
  }
}
```

### 11.4 GeoCoordinates

```json
{
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 13.7563,
    "longitude": 100.5018
  },
  "hasMap": "https://maps.google.com/?q=13.7563,100.5018"
}
```

### 11.5 Amenity Features (Thai Real Estate Specific)

```json
{
  "amenityFeature": [
    {"@type": "LocationFeatureSpecification", "name": "สระว่ายน้ำ (Swimming Pool)", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "ฟิตเนส (Fitness Center)", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "สวนส่วนกลาง (Garden)", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "ที่จอดรถ (Parking)", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "รปภ. 24 ชม. (24hr Security)", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "คีย์การ์ด (Key Card Access)", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "CCTV", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "ล็อบบี้ (Lobby Lounge)", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Co-Working Space", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "EV Charger", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Sky Lounge / Rooftop", "value": true},
    {"@type": "LocationFeatureSpecification", "name": "Shuttle to BTS", "value": true}
  ]
}
```

---

## 12. Market Data Sources & Citable Statistics {#12-market-data-sources}

### 12.1 Official / Government Sources

| Source | Data Type | URL | Citation Weight |
|--------|-----------|-----|-----------------|
| **REIC** (Real Estate Information Center) | Price indices, supply/demand, transfers | reic.or.th | Very High |
| **Bank of Thailand** | Mortgage rates, LTV rules, housing loan data | bot.or.th | Very High |
| **National Statistical Office** | Housing census, construction permits | nso.go.th | High |
| **กรมที่ดิน (Dept. of Lands)** | Transfer statistics, ownership data | dol.go.th | Very High |
| **กรมสรรพากร (Revenue Dept.)** | Tax collection from property transfers | rd.go.th | High |

### 12.2 Industry / Private Sources

| Source | Data Type | Citation Weight |
|--------|-----------|-----------------|
| **CBRE Thailand** | Market reports, Grade A office, luxury condo | High |
| **JLL Thailand** | Commercial & residential market outlook | High |
| **Knight Frank Thailand** | Luxury residential, hotel/resort | High |
| **Colliers Thailand** | Market research, investment advisory | High |
| **DDproperty Property Index** | Asking price trends, search demand | Medium-High |
| **Hipflat Price Analytics** | Transaction price data, neighborhood comparisons | Medium |
| **Baania Price Index** | Residential price index | Medium |
| **AREA (Agency for Real Estate Affairs)** | Developer-focused research | Medium-High |
| **TREBS (Thai Real Estate Business School)** | Education, licensing, research | Medium |

### 12.3 Key Market Statistics (Reference Framework)

**Note:** These are illustrative ranges based on pre-2025 trends. Always verify with latest REIC/BOT data before publishing.

**Bangkok Condo Market:**
- New supply: ~50,000-60,000 units/year (pre-COVID peak was ~65,000)
- Average price: ~100,000-140,000 THB/sq.m. (CBD), ~60,000-90,000 THB/sq.m. (city fringe)
- Take-up rate: 30-40% within launch year for well-located projects
- Foreign buyer share: ~20-25% of condo transfers in Bangkok

**LTV (Loan-to-Value) Regulations (Bank of Thailand):**
- 1st mortgage: Up to 100% LTV (for units under 10M THB)
- 2nd mortgage: Max 80% LTV
- 3rd+ mortgage: Max 70% LTV
- These rules have been periodically relaxed/tightened; check BOT for current status

**Transfer volumes:**
- Bangkok residential transfers: ~180,000-200,000 units/year (all types)
- Nationwide: ~700,000-800,000 transactions/year

---

## 13. GEO Strategy Playbook {#13-geo-strategy-playbook}

### 13.1 Content Architecture for AI Citation

**Tier 1 — Pillar Pages (High Authority, Evergreen):**
- "Complete Guide to Buying Property in Thailand" (Thai + English)
- "Foreign Ownership of Condominiums in Thailand: Legal Guide"
- "Bangkok Neighborhood Guide: Where to Buy Property"
- "Thai Real Estate Transfer Fees & Taxes Explained"
- "Condo vs House vs Townhouse in Thailand: Complete Comparison"

**Tier 2 — Data Pages (Updated Quarterly):**
- "Bangkok Condo Price Index Q1 2026"
- "Top 10 BTS Stations for Condo Investment 2026"
- "Phuket Villa Market Report 2026"
- "Average Rent by Area: Bangkok 2026"

**Tier 3 — Long-tail Content (AI Answer Targets):**
- FAQ pages targeting specific questions
- "How to" guides (how to check condo quota, how to transfer ownership)
- Comparison articles (Project A vs Project B)
- Area guides with specific data points

### 13.2 Structured Data Implementation Checklist

- [ ] `RealEstateListing` on every property listing page
- [ ] `RealEstateAgent` / `Organization` on about/contact pages
- [ ] `FAQPage` on guide and help pages
- [ ] `BreadcrumbList` on all pages
- [ ] `AggregateRating` on agent/developer profiles
- [ ] `HowTo` on process/guide pages
- [ ] `VideoObject` on pages with video tours
- [ ] `LocalBusiness` on office/showroom pages
- [ ] `WebPage` with `speakable` property for voice search
- [ ] `GeoCoordinates` on every listing with lat/lng

### 13.3 Bilingual Content Strategy

**For GEO, bilingual pages have a significant advantage:**

1. **URL structure:**
   - `example.com/th/คอนโด-สุขุมวิท/` (Thai version)
   - `example.com/en/condo-sukhumvit/` (English version)
   - Use `hreflang` tags to connect them

2. **Hreflang implementation:**
   ```html
   <link rel="alternate" hreflang="th" href="https://example.com/th/คอนโด-สุขุมวิท/" />
   <link rel="alternate" hreflang="en" href="https://example.com/en/condo-sukhumvit/" />
   <link rel="alternate" hreflang="x-default" href="https://example.com/en/condo-sukhumvit/" />
   ```

3. **Content parity:** Both versions should have equivalent depth, not just translation

4. **Schema in both languages:** Use `inLanguage` property

### 13.4 Citation Earning Tactics

1. **Original research:** Conduct and publish quarterly price surveys
2. **Data visualization:** Create embeddable charts (price trends, supply pipeline)
3. **Expert quotes:** Include named expert analysis with credentials
4. **Government data synthesis:** Repackage REIC/BOT data into accessible formats
5. **Case studies:** Document specific transactions (anonymized) with numbers
6. **Regulatory updates:** Be first to publish analysis of new regulations
7. **Comparison tools:** Build interactive tools (mortgage calculator, price comparison)
8. **Annual reports:** Publish comprehensive market reports (PDF + web)

### 13.5 Technical SEO Essentials

- **Page speed:** Property image optimization (WebP, lazy loading, CDN)
- **Mobile-first:** 80%+ of Thai property searches are mobile
- **Core Web Vitals:** LCP < 2.5s critical for image-heavy listing pages
- **Internal linking:** Hub-and-spoke from area pages to individual listings
- **XML sitemap:** Separate sitemaps for listings, articles, area pages
- **Canonical tags:** Prevent duplicate content from filter/sort parameters
- **Pagination:** Use `rel="next"` / `rel="prev"` or infinite scroll with proper crawlability

### 13.6 AI-Specific Optimization

1. **Concise, citable sentences:** AI engines prefer extracting single sentences that directly answer questions.
   - Bad: "There are many rules about foreign ownership that you should know about."
   - Good: "Foreigners can own condominium units in freehold in Thailand, with total foreign ownership capped at 49% of a building's total sellable area under the Condominium Act B.E. 2522."

2. **Structured data as AI signals:** Schema markup helps AI engines understand entities, relationships, and facts.

3. **Source attribution:** Cite specific laws, sections, and government bodies to increase trust signals.

4. **Freshness signals:** Include "Last updated: [date]" and update regularly.

5. **Entity optimization:** Ensure your brand, author names, and project names are consistent across the web to build entity recognition in AI knowledge graphs.

---

## Appendix A: Quick Reference — Schema Type Selection

| Property Type | Recommended Schema | Notes |
|---------------|-------------------|-------|
| Condo for sale | `RealEstateListing` + `Apartment` | Use `Apartment` as `about` |
| House for sale | `RealEstateListing` + `SingleFamilyResidence` | Include `lotSize` |
| Townhouse | `RealEstateListing` + `House` | Add `additionalType: "Townhouse"` |
| Villa | `RealEstateListing` + `House` | Add `additionalType: "Villa"` |
| Land | `RealEstateListing` + `Place` | Use `lotSize`, `geo` |
| Condo for rent | `RealEstateListing` + `Apartment` | Add `leaseLength` |
| Agent profile | `RealEstateAgent` | Extend `LocalBusiness` |
| Developer | `Organization` + `RealEstateAgent` | Include `makesOffer` |
| Project page | `ApartmentComplex` or `Place` | Group multiple units |

## Appendix B: Thai Real Estate Keyword Clusters

### Buy Intent (ซื้อ)
- คอนโดใหม่ [location] 2026
- บ้านเดี่ยว [location] ราคา
- ทาวน์โฮม ราคาถูก [location]
- โครงการใหม่ [developer] 2026
- คอนโดราคาไม่เกิน 3 ล้าน [location]
- บ้าน [location] ผ่อนเดือนละ [amount]

### Rent Intent (เช่า)
- เช่าคอนโด [location] เดือนละ [amount]
- ห้องเช่า ใกล้ [landmark/station]
- คอนโดให้เช่า [location] ตกแต่งครบ
- rent condo [location] fully furnished

### Research Intent (ค้นหาข้อมูล)
- รีวิว [project name]
- [project name] ดีไหม
- เปรียบเทียบ [project A] กับ [project B]
- ค่าส่วนกลาง [project name]
- [developer name] โครงการไหนดี

### Investment Intent (ลงทุน)
- คอนโดลงทุน ปล่อยเช่า [location]
- yield คอนโด [location]
- อสังหาฯ ลงทุน 2026
- passive income อสังหาริมทรัพย์

## Appendix C: Common Area Fee Ranges (Bangkok, Reference)

| Project Grade | CAM Fee (THB/sq.m./month) |
|---------------|--------------------------|
| Ultra-luxury (>200K/sqm) | 80-120+ |
| Luxury (150-200K/sqm) | 60-90 |
| Upper mid (100-150K/sqm) | 45-65 |
| Mid-range (60-100K/sqm) | 35-50 |
| Affordable (<60K/sqm) | 25-40 |

---

*This document is a knowledge reference for GEO/SEO strategy. All regulatory information should be verified against current legislation. Market statistics should be refreshed with latest REIC, BOT, and industry reports before publication.*

*Key government sources for verification:*
- *กรมที่ดิน: dol.go.th*
- *REIC: reic.or.th*
- *ธนาคารแห่งประเทศไทย: bot.or.th*
- *สคบ. (OCPB): ocpb.go.th*
