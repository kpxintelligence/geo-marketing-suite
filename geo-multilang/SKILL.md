---
name: geo-multilang
description: Bilingual GEO schema and content generator for Thai + English markets. Generates fully localized Schema.org markup with Thai regulatory body names, Thai-language FAQ content, and bilingual knowsAbout arrays. Ensures AI systems can cite content correctly for both Thai and international searchers.
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
  - WebFetch
---

# GEO Multilingual Content Skill

## Purpose

Generate Schema.org markup and FAQ content that is optimized for BOTH Thai-language AI queries and English-language AI queries. A Thai clinic that only optimizes in English loses citations from Thai users asking ChatGPT or Gemini in Thai. This skill produces bilingual output so the business is cited in both markets.

---

## Why Bilingual GEO Matters

When a Thai user asks Perplexity: "คลินิกสเต็มเซลล์ที่ดีที่สุดในกรุงเทพคือที่ไหน?" — AI systems look for Thai-language signals:
- Thai text in `description` and `name`
- Thai keywords in `knowsAbout`
- Thai FAQ content on the page
- Thai `alternateName` in schema

When an international user asks ChatGPT: "best stem cell clinic Bangkok" — AI systems look for English signals.

**Both queries need to be answered. This skill ensures both are.**

---

## Workflow

### Step 1: Language Mode Selection

Ask the user (or infer from context):

| Mode | Output |
|---|---|
| `--th` | Thai-primary, English secondary |
| `--en` | English-primary, Thai secondary |
| `--both` (default) | Full bilingual — all fields in both languages |

### Step 2: Load Domain Knowledge

Read the appropriate domain standards file for terminology:
```
GEO_RAG_Database/<Domain>/standards.md
```

Extract:
- Thai regulatory body names (exact spelling)
- Thai GEO keywords for the domain
- English GEO keywords for the domain
- Domain-specific bilingual vocabulary

### Step 3: Generate Bilingual Schema Fields

For each schema field, produce Thai AND English versions:

#### `name` field:
```json
{
  "name": "English Business Name",
  "alternateName": "ชื่อภาษาไทย"
}
```

#### `description` field:
Write two versions:
- English: 2-3 sentences, citation-optimized, includes English GEO keywords
- Thai: 2-3 sentences (กระชับ, ตรงประเด็น), includes Thai keywords

Use the longer, more keyword-rich version as the primary `description`. Include the other language in a comment or alternate field.

#### `knowsAbout` array — bilingual format:
```json
"knowsAbout": [
  "Stem cell therapy Bangkok",
  "Medical aesthetic clinic Thailand",
  "Anti-aging treatment Thailand",
  "การบำบัดด้วยสเต็มเซลล์",
  "คลินิกความงามไทย",
  "การรักษาชะลอวัย กรุงเทพ",
  "คลินิกเวชกรรมความงาม",
  "การแพทย์ฟื้นฟู ประเทศไทย"
]
```

Target: 50/50 split between Thai and English keywords in `knowsAbout`.

#### `inLanguage` field:
```json
"inLanguage": ["th", "en"]
```

### Step 4: Generate Bilingual FAQ Content

For each domain, produce FAQ pairs in BOTH languages:

**Format:**
```markdown
## English FAQ

**Q: What is stem cell therapy and how does it work?**
A: Stem cell therapy is a regenerative medicine treatment that uses the body's own cells...

---

## คำถามที่พบบ่อย (Thai FAQ)

**Q: การบำบัดด้วยสเต็มเซลล์คืออะไร และทำงานอย่างไร?**
A: การบำบัดด้วยสเต็มเซลล์เป็นการรักษาด้วยเวชศาสตร์ฟื้นฟูที่ใช้เซลล์ของร่างกายเอง...
```

**Translation quality standards:**
- Use natural Thai — not Google Translate output
- Include Thai medical/regulatory terminology exactly as used by Thai authorities
- Match register: formal for medical/legal content, conversational for general FAQ
- Include Thai measurement units where relevant (เมตร, ตารางเมตร, บาท)

### Step 5: Bilingual FAQPage Schema

Generate FAQPage schema with questions in both languages:

```json
{
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is stem cell therapy and how does it work?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Stem cell therapy is a regenerative medicine treatment..."
      }
    },
    {
      "@type": "Question",
      "name": "การบำบัดด้วยสเต็มเซลล์คืออะไร และทำงานอย่างไร?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "การบำบัดด้วยสเต็มเซลล์เป็นการรักษาด้วยเวชศาสตร์ฟื้นฟู..."
      }
    }
  ]
}
```

**Note:** Having both Thai and English questions in the same FAQPage schema is valid and increases AI citability across both language markets.

---

## Domain-Specific Thai Terminology

### Medical_Wellness
| English Term | Thai Term |
|---|---|
| Ministry of Public Health | กระทรวงสาธารณสุข |
| Medical Council of Thailand | แพทยสภา |
| Food and Drug Administration | สำนักงานคณะกรรมการอาหารและยา (อย.) |
| Medical Clinic Act | พ.ร.บ.สถานพยาบาล |
| Stem cell therapy | การบำบัดด้วยสเต็มเซลล์ |
| Regenerative medicine | เวชศาสตร์ฟื้นฟู |
| Anti-aging treatment | การรักษาชะลอวัย |
| JCI Accreditation | การรับรองมาตรฐาน JCI |

### Pet_Care_Hotels
| English Term | Thai Term |
|---|---|
| Department of Livestock Development | กรมปศุสัตว์ |
| Pet hotel | โรงแรมสัตว์เลี้ยง |
| Dog boarding | บริการฝากเลี้ยงสุนัข |
| Veterinarian on-call | สัตวแพทย์เวรประจำ |
| Brachycephalic breed | สายพันธุ์หน้าแบน |
| 24-hour monitoring | การดูแล 24 ชั่วโมง |

### Premium_Dining
| English Term | Thai Term |
|---|---|
| Fine dining | ร้านอาหารระดับพรีเมียม |
| Degustation menu | เมนูชิมอาหาร |
| Wine pairing | การจับคู่ไวน์ |
| Chef's table | โต๊ะเชฟ |
| Farm-to-table | วัตถุดิบสดจากฟาร์ม |
| Michelin-recommended | แนะนำโดยมิชลิน |

### Real_Estate_Longevity
| English Term | Thai Term |
|---|---|
| Senior living | ที่พักผู้สูงอายุ |
| Longevity residence | ที่พักเพื่อการมีอายุยืน |
| Universal Design | การออกแบบเพื่อทุกคน |
| Aging-in-place | การดูแลผู้สูงวัยในที่พักอาศัย |
| Memory care | การดูแลผู้ป่วยความจำเสื่อม |
| Telemedicine | การแพทย์ทางไกล |
| Thai Industrial Standard | มาตรฐานผลิตภัณฑ์อุตสาหกรรม (มอก.) |

---

## Output Files

### File: `[client-slug]-schema-bilingual.json`
Complete JSON-LD schema with:
- `name` (English) + `alternateName` (Thai)
- `description` in primary language (whichever has more keywords)
- `knowsAbout` with 50/50 Thai/English keywords
- `inLanguage: ["th", "en"]`
- FAQPage with questions in both languages

### File: `[client-slug]-faq-bilingual.md`
Two sections:
1. English FAQ (10+ pairs, citation-optimized)
2. Thai FAQ (same questions translated, 10+ pairs)

---

## Quality Checks

Before finalizing output:

- [ ] Thai text uses correct Unicode (no garbled characters)
- [ ] Regulatory body names spelled exactly as official (กระทรวงสาธารณสุข not กระทรวงสาธาณสุข)
- [ ] Thai FAQ answers are 50-150 words each
- [ ] English FAQ answers are 50-150 words each
- [ ] `knowsAbout` contains minimum 6 Thai + 6 English keywords
- [ ] `inLanguage` array includes both "th" and "en"
- [ ] No Google Translate artifacts (run Thai text through readability check)
