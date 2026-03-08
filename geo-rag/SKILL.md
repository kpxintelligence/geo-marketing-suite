---
name: geo-rag
description: Multi-domain RAG knowledge routing for GEO schema generation. Detects business domain from URL or description, loads domain-specific knowledge (Medical_Wellness, Pet_Care_Hotels, Premium_Dining, Real_Estate_Longevity), and generates accurate schema markup using industry-specific standards. Prevents cross-contamination of regulatory standards between domains.
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
  - WebFetch
---

# GEO Multi-Domain RAG Skill

## Purpose

This skill extends the geo-schema skill with **domain-specific knowledge retrieval**. Before generating any Schema.org markup, it loads the correct industry knowledge base to ensure:

- Medical schemas use Thai MOPH / อย. / แพทยสภา standards — not hotel hygiene rules
- Pet hotel schemas reference กรมปศุสัตว์ regulations — not restaurant health codes
- Fine dining schemas use Michelin/WSET vocabulary — not medical terminology
- Real estate schemas apply มอก. 2208 / WELL Building standards — not clinical protocols

**Core principle:** Each business domain has its own regulatory ecosystem, vocabulary, and schema patterns. Mixing them produces hallucinated or incorrect structured data.

---

## Domain Detection Protocol

### Step 1: Identify the Business Domain

Analyze the URL, business name, or description provided by the user. Map to one of the canonical domains:

| User Input (examples) | Canonical Domain | Knowledge Folder |
|---|---|---|
| clinic, hospital, wellness center, stem cell, aesthetic medicine, IV therapy, anti-aging | **Medical_Wellness** | `GEO_RAG_Database/Medical_Wellness/` |
| pet hotel, dog boarding, cat boarding, pet grooming, kennel | **Pet_Care_Hotels** | `GEO_RAG_Database/Pet_Care_Hotels/` |
| restaurant, fine dining, Italian, tasting menu, wine bar, bistro | **Premium_Dining** | `GEO_RAG_Database/Premium_Dining/` |
| senior living, retirement community, wellness village, longevity residence, retirement home | **Real_Estate_Longevity** | `GEO_RAG_Database/Real_Estate_Longevity/` |

### Step 2: Fetch Domain Knowledge

Use the `rag_loader.py` script OR directly read the relevant knowledge files:

```bash
python3 scripts/rag_loader.py --domain "<DOMAIN>" --query "<user query>"
```

OR read manually:
```
GEO_RAG_Database/<DOMAIN>/standards.md
GEO_RAG_Database/<DOMAIN>/keywords.md  (if exists)
GEO_RAG_Database/<DOMAIN>/faq.md       (if exists)
```

### Step 3: Load Domain Schema Template

Load the corresponding schema template from:
```
schema/medical-wellness.json       → Medical_Wellness
schema/pet-care-hotels.json        → Pet_Care_Hotels
schema/premium-dining.json         → Premium_Dining
schema/real-estate-longevity.json  → Real_Estate_Longevity
```

---

## Generation Workflow

### Phase 1: Domain Knowledge Loading

1. Detect domain from user input (URL or description)
2. Load `standards.md` from the detected domain folder
3. Extract relevant sections based on the specific query
4. Note: **Never mix knowledge between domains** — if uncertain, ask the user to confirm

### Phase 2: Website Analysis (if URL provided)

If the user provides a URL:
1. Fetch the homepage and key pages
2. Extract: business name, address, phone, services, opening hours, social links
3. Cross-reference extracted data with domain standards to validate accuracy
4. Flag any compliance claims that need verification (e.g., "JCI Accredited" — check schema representation)

### Phase 3: Schema Generation with Domain Context

Using the loaded domain knowledge:

1. Select the correct schema `@type` for the domain:

| Domain | Primary Schema Type | Secondary Types |
|---|---|---|
| Medical_Wellness | `MedicalClinic` | `Physician`, `MedicalTherapy`, `MedicalProcedure` |
| Pet_Care_Hotels | `LocalBusiness` + `AnimalShelter` | `Service`, `LocationFeatureSpecification` |
| Premium_Dining | `Restaurant` | `Menu`, `MenuSection`, `Person` (chef), `ReserveAction` |
| Real_Estate_Longevity | `RealEstateAgent` + `LodgingBusiness` | `Product`, `LocationFeatureSpecification` |

2. Populate schema with verified client data (replace ALL_CAPS placeholders)
3. Apply domain-specific vocabulary from knowledge base (Thai regulatory body names, certification names, etc.)
4. Include `knowsAbout` array with domain-specific GEO keywords from standards

### Phase 4: Domain-Specific Validation

After generation, validate against domain rules:

**Medical_Wellness checks:**
- [ ] `medicalSpecialty` uses correct Schema.org enumeration values
- [ ] Thai regulatory credentials use proper Thai names (กระทรวงสาธารณสุข, not just "Ministry of Health")
- [ ] Doctor/physician schema includes `alumniOf` for E-E-A-T signals
- [ ] No specific medical claims in `description` that could violate Thai medical advertising laws (พ.ร.บ.สถานพยาบาล)

**Pet_Care_Hotels checks:**
- [ ] Verify animal types covered (dog/cat/rabbit/bird) and use correct `Service` names
- [ ] `amenityFeature` includes veterinary access claim — verify this is accurate before including
- [ ] If boarding small animals: mention species-specific care (brachycephalic breeds, exotic pets)

**Premium_Dining checks:**
- [ ] `servesCuisine` uses correct values (e.g., "Italian", not "Italiana")
- [ ] Michelin mentions in `award` only if client has confirmed — never assume
- [ ] `hasMenu` URL is functional and points to actual menu page
- [ ] Chef schema (`founder` or `employee`) includes credentials for E-E-A-T

**Real_Estate_Longevity checks:**
- [ ] Certifications in `hasCredential` must be real (WELL, FITWEL, EIA approval)
- [ ] Prices in `hasOfferCatalog` match actual pricing (from website or client confirmation)
- [ ] `amenityFeature` medical claims (on-site clinic, 24hr emergency) must be verified

---

## Output Format

Generate two files:

### 1. `[client-slug]-schema.json`
Complete, production-ready JSON-LD schema with all placeholders replaced by real client data.

### 2. `[client-slug]-rag-context.md`
A brief summary document showing:
- Domain detected
- Key standards applied
- Data sources used
- Any data gaps that need client confirmation
- Implementation instructions (where to add the script tag)

---

## Multi-Domain Businesses

Some businesses span multiple domains (e.g., a wellness resort that has both a restaurant AND a medical spa):

1. Generate **separate schema objects** for each domain
2. Use `@graph` array to combine them in one JSON-LD block
3. Each sub-schema uses its own domain knowledge
4. Link them via `@id` references where appropriate

Example structure:
```json
{
  "@context": "https://schema.org",
  "@graph": [
    { "@type": "MedicalClinic", "@id": "SITE_URL/#clinic", ... },
    { "@type": "Restaurant", "@id": "SITE_URL/#restaurant", ... },
    { "@type": "LodgingBusiness", "@id": "SITE_URL/#resort", ... }
  ]
}
```

---

## Fallback Protocol

If the domain cannot be determined from user input:

1. Ask the user: "What type of business is this? (Medical clinic / Pet hotel / Fine dining / Senior living / Other)"
2. If "Other" — proceed with standard geo-schema skill (no domain RAG applied)
3. Document the unmatched domain in output for future knowledge base expansion

---

## Integration with Other Skills

This skill **wraps** the geo-schema skill with domain context:

```
User Request
    ↓
geo-rag (detects domain, loads knowledge)
    ↓
geo-schema (generates schema with domain context injected)
    ↓
Output: domain-accurate, GEO-optimized schema
```

After schema generation, optionally chain with:
- **geo-content**: Audit existing page content for domain E-E-A-T signals
- **geo-citability**: Score domain-specific FAQ content for AI citation potential
- **geo-llmstxt**: Generate llms.txt section for this business domain

---

## Adding New Domains

To add a new industry domain:

1. Create folder: `GEO_RAG_Database/<NewDomain>/`
2. Add `standards.md` with: regulations, vocabulary, schema patterns, GEO keywords
3. Create schema template: `schema/<new-domain>.json`
4. Add domain alias to `scripts/rag_loader.py` DOMAIN_ALIASES dict
5. Update detection table in this SKILL.md

Current domains: Medical_Wellness, Pet_Care_Hotels, Premium_Dining, Real_Estate_Longevity
