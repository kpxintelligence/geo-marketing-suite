---
name: geo-onboarding
description: Client intake and project setup agent for new GEO optimization engagements. Collects all required business data through a structured conversation, validates inputs, detects domain, creates the client folder structure, and generates a GEO baseline report with quick win recommendations. Run this first for every new client.
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
  - WebFetch
---

# GEO Client Onboarding Skill

## Purpose

Streamline the start of every new GEO engagement. Instead of ad-hoc questions across multiple sessions, this skill runs a structured intake process that collects all the data needed to run the full GEO toolkit — domain detection, schema generation, FAQ content, competitor analysis, and citation monitoring.

**Run this FIRST for every new client. It creates the foundation everything else builds on.**

---

## Onboarding Workflow

### Phase 1: Business Discovery

Ask the user the following questions in a conversational flow (don't dump all questions at once — ask 2-3 at a time and wait for responses):

**Block 1: Basic Identity**
1. What is the business name? (both Thai and English if applicable)
2. What is the website URL?
3. What city/area is the business located in?

**Block 2: Business Type**
4. What type of business is this? (Offer choices: Medical/Wellness clinic | Pet hotel/boarding | Restaurant/Fine dining | Senior living/Retirement | Other)
5. What are the top 3-5 services or products offered?
6. Who is the target customer? (Local Thai / Expat / Medical tourist / Mixed)

**Block 3: Credentials and Authority**
7. Does the business have any certifications or accreditations? (e.g., JCI, ISO, Michelin, WELL Building)
8. Are there any notable staff members? (doctors with credentials, award-winning chefs, etc.)
9. Does the business have reviews? If so, approximately how many and what rating?

**Block 4: Current Digital Presence**
10. Is there an existing Google Business Profile / Google Maps listing?
11. What social media platforms is the business on? (Facebook, Instagram, LINE, YouTube, LinkedIn)
12. Are there any press mentions, awards, or media coverage?

**Block 5: Technical Access**
13. Does the client have access to add code to their website? (to implement schema)
14. What website platform do they use? (WordPress, Wix, Squarespace, custom, etc.)
15. Are there any existing SEO efforts or agencies involved?

### Phase 2: URL Analysis

If a URL was provided in Phase 1:

1. Fetch the homepage using WebFetch
2. Extract:
   - Business name, address, phone, email from footer/header
   - Existing schema markup (look for `application/ld+json`)
   - Social media links
   - Services mentioned
   - Opening hours if visible
3. Pre-fill as much of the client profile as possible from the fetched data
4. Only ask the user to confirm or fill in gaps — don't make them repeat what's already on their website

### Phase 3: Domain Detection and Validation

Map the business to one of the canonical GEO domains:

| Business Type | Canonical Domain |
|---|---|
| Clinic, hospital, wellness center, medical spa, aesthetic clinic | Medical_Wellness |
| Pet hotel, dog boarding, cat boarding, grooming, kennel | Pet_Care_Hotels |
| Restaurant, fine dining, wine bar, tasting menu, bistro | Premium_Dining |
| Senior living, retirement home, longevity residence, wellness village | Real_Estate_Longevity |

If multi-domain (e.g., resort with restaurant AND medical spa):
- Identify primary domain (highest revenue activity)
- Note secondary domains for multi-schema generation

### Phase 4: Create Client Folder Structure

Create the following file structure:

```
clients/
└── [client-slug]/
    ├── profile.md              ← Master client data file
    ├── baseline-audit.md       ← Initial GEO score snapshot
    ├── citation-history.json   ← Monthly citation tracking (empty on start)
    └── assets/
        └── README.md           ← Instructions for client to add logo, photos
```

**client-slug format:** `[business-type]-[location]-[name]`
Examples: `clinic-bangkok-celltherapy`, `restaurant-thonglor-osteria`, `pethotel-sukhumvit-pawsome`

### Phase 5: Generate Client Profile

Write `clients/[client-slug]/profile.md`:

```markdown
# Client Profile: [Business Name]

**Date Created:** [Date]
**Domain:** [Medical_Wellness | Pet_Care_Hotels | Premium_Dining | Real_Estate_Longevity]
**Status:** Active

---

## Business Identity

| Field | Value |
|---|---|
| Business Name (EN) | [Name] |
| Business Name (TH) | [Thai Name] |
| URL | [URL] |
| Business Type | [Type] |
| Location | [City, District] |
| Address (full) | [Full Address] |
| Phone | [Phone] |
| Email | [Email] |
| Target Audience | [Local Thai / Expat / Medical Tourist / Mixed] |

---

## Services / Products

1. [Service 1]
2. [Service 2]
3. [Service 3]
4. [Service 4]
5. [Service 5]

---

## Credentials & Authority

- **Certifications:** [List]
- **Awards:** [List]
- **Key Staff:** [Name, Title, Credentials]
- **Media Mentions:** [List]

---

## Reviews

- **Google Reviews:** [Count] reviews, [X.X] rating
- **Facebook Reviews:** [Count] reviews, [X.X] rating
- **Other:** [Platform, count, rating]

---

## Digital Presence

| Platform | URL | Status |
|---|---|---|
| Google Maps | [URL] | ✅/❌ |
| Facebook | [URL] | ✅/❌ |
| Instagram | [URL] | ✅/❌ |
| LINE Official | [URL] | ✅/❌ |
| YouTube | [URL] | ✅/❌ |
| LinkedIn | [URL] | ✅/❌ |
| TripAdvisor | [URL] | ✅/❌ |
| DDProperty | [URL] | ✅/❌ |

---

## Website Technical Notes

- **Platform:** [WordPress / Wix / Custom / etc.]
- **Can Add Schema:** [Yes / No / Needs confirmation]
- **Existing Schema:** [None / Basic / Rich — describe]
- **AI Crawlers:** [Allowed / Blocked / Unknown]
- **llms.txt:** [Exists / Missing]

---

## GEO Quick Wins (Identified at Onboarding)

1. [Quick win 1 — e.g., "Add FAQPage schema — no existing schema found"]
2. [Quick win 2]
3. [Quick win 3]
4. [Quick win 4]
5. [Quick win 5]

---

## Notes

[Any special considerations, client concerns, or important context]
```

### Phase 6: Generate Baseline GEO Audit

Run a quick (5-minute) baseline audit to establish starting scores. Use the same rubric as geo-audit but without deep crawling:

| Signal | Status | Score |
|---|---|---|
| Schema present | ✅/❌ | 0/2 |
| Correct schema type | ✅/❌ | 0/2 |
| aggregateRating in schema | ✅/❌ | 0/1 |
| sameAs links (5+) | ✅/❌ | 0/2 |
| FAQ content / FAQPage schema | ✅/❌ | 0/1 |
| llms.txt present | ✅/❌ | 0/1 |
| AI crawlers allowed | ✅/❌ | 0/2 |
| Brand presence (external mentions) | ✅/❌ | 0/1 |
| **Baseline GEO Score** | | **[X]/12** |

Write this to `clients/[client-slug]/baseline-audit.md`.

---

## Phase 7: Generate Onboarding Summary

Print a summary for the user:

```markdown
# GEO Onboarding Complete: [Business Name]

**Client slug:** `[client-slug]`
**Domain detected:** [Domain]
**Baseline GEO Score:** [X]/12

## Files Created
- `clients/[client-slug]/profile.md`
- `clients/[client-slug]/baseline-audit.md`
- `clients/[client-slug]/citation-history.json`

## Recommended First Steps

Based on the baseline audit, here are the highest-impact actions:

1. **[Top Priority]** — [Why it matters] — Run: `/geo-rag --client [slug]`
2. **[Second Priority]** — [Why it matters]
3. **[Third Priority]** — [Why it matters]

## Next Skills to Run

```
/geo-rag --client [slug]        ← Generate domain-accurate schema
/geo-content-writer --client [slug]  ← Write FAQ content
/geo-competitor --client [slug]  ← Competitor gap analysis
/geo-monitor --client [slug]     ← Set citation baseline
```

**Estimated time to implement quick wins:** [X hours]
**Expected GEO score after Month 1:** [X]/12
```

---

## Data Validation Rules

Before writing the profile, validate:

- [ ] URL is accessible (attempt WebFetch — note if site is down)
- [ ] Phone number format: +66 XX XXXX XXXX for Thai numbers
- [ ] Business domain is confidently identified (if uncertain, flag it)
- [ ] At least 3 services/products are identified
- [ ] Social links are actual platform links (not just "Facebook" without URL)
- [ ] Review count is approximate — note if unverified ("~50 reviews per client estimate")

---

## Handling Incomplete Data

If the client cannot provide certain data:

| Missing Data | Action |
|---|---|
| Address | Note "Address to be confirmed by client" — don't guess |
| Review count | Fetch from Google Maps if URL provided |
| Staff credentials | Note "Credentials to be supplied by client for E-E-A-T" |
| Certifications | Mark as "PENDING VERIFICATION" in schema — don't add unverified claims |
| Social URLs | List platforms they mentioned, mark URLs as "PENDING" |

**Important:** Never fabricate client data. Incomplete profiles are correct. Profiles with guessed data are dangerous (incorrect schema can harm credibility).

---

## Integration with Full GEO Workflow

After onboarding, the full workflow is:

```
geo-onboarding → [creates client profile]
     ↓
geo-rag → [generates schema using profile + domain knowledge]
     ↓
geo-content-writer → [creates FAQ content using profile]
     ↓
geo-multilang → [adds Thai/English bilingual versions]
     ↓
geo-competitor → [finds and scores competitors]
     ↓
geo-monitor → [establishes citation baseline]
     ↓
[monthly] geo-monitor → [tracks citation rate over time]
```
