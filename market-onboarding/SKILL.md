---
name: market-onboarding
description: Client intake and project setup for new marketing engagements. Collects business data through structured conversation, analyzes current marketing maturity, detects service needs, creates client folder structure, and generates a marketing baseline report with quick win recommendations. Run this first for every new marketing client.
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
  - WebFetch
---

# Marketing Client Onboarding Skill

## Purpose

Streamline the start of every new marketing engagement. Instead of ad-hoc questions across multiple sessions, this skill runs a structured intake process that collects all the data needed for the full marketing toolkit — audits, proposals, campaigns, content, and reporting.

**Run this FIRST for every new marketing client. It creates the foundation everything else builds on.**

---

## Onboarding Workflow

### Phase 1: Business Discovery

Ask the user the following questions in a conversational flow (2-3 at a time, wait for responses):

**Block 1: Basic Identity**
1. What is the business/company name? (both Thai and English if applicable)
2. What is the website URL?
3. What industry/vertical are they in?
4. Where are they located? (city/country, or "fully online")

**Block 2: Business Model**
5. What is their business model? (B2B / B2C / D2C / Marketplace / SaaS / Service / Hybrid)
6. What are their top 3-5 products or services?
7. Who is their ideal customer? (demographics, psychographics, pain points)
8. What is the average deal value / customer lifetime value? (approximate is fine)

**Block 3: Current Marketing**
9. What marketing channels are they currently using? (SEO, paid ads, social, email, content, PR, offline)
10. What is their approximate monthly marketing budget? (or "not yet established")
11. What tools/platforms do they use? (Google Ads, Meta Ads, HubSpot, Mailchimp, Shopify, etc.)
12. Have they worked with agencies or consultants before? What went well or poorly?

**Block 4: Goals and Pain Points**
13. What are their top 3 marketing goals? (leads, revenue, brand awareness, traffic, retention, etc.)
14. What is their biggest marketing frustration right now?
15. What does success look like in 6 months? 12 months? (specific numbers if possible)
16. What is the decision timeline and who are the key stakeholders?

**Block 5: Digital Presence**
17. What social media platforms are they active on? (Facebook, Instagram, LINE, YouTube, LinkedIn, TikTok, X)
18. Do they have an email list? How large? What platform?
19. Do they have a Google Business Profile?
20. Are there any press mentions, awards, or media coverage?

### Phase 2: URL Analysis

If a URL was provided in Phase 1:

1. Fetch the homepage using WebFetch
2. Extract:
   - Business name, tagline, value proposition from header/hero
   - Products/services mentioned
   - Social media links
   - Contact information (phone, email, address)
   - Tech stack indicators (WordPress, Shopify, Wix, custom)
   - Existing tracking (Google Analytics, Meta Pixel, etc.)
   - Blog/content section (exists? frequency?)
   - Lead capture mechanisms (forms, popups, CTAs)
   - E-commerce indicators (cart, pricing, product pages)
3. Pre-fill as much of the client profile as possible
4. Only ask the user to confirm or fill in gaps

### Phase 3: Marketing Maturity Assessment

Score the client's current marketing maturity to determine the right service level:

| Level | Name | Characteristics | Typical Need |
|---|---|---|---|
| 1 | **Startup** | No marketing system, DIY, <6 months in business | Full-stack setup from scratch |
| 2 | **Foundation** | Basic website + social, sporadic posting, no paid ads | Strategy + channel setup |
| 3 | **Growing** | Some channels active, inconsistent results, no analytics | Optimization + measurement |
| 4 | **Established** | Multi-channel, basic analytics, wants to scale | Scale + efficiency |
| 5 | **Advanced** | Data-driven, agency experience, specific optimization goals | Specialized expertise |

**Maturity Detection Signals:**
- Level 1: No website or just a placeholder, no social media
- Level 2: Website exists but no blog, social accounts exist with <500 followers
- Level 3: Active social media, some paid ads, but no clear attribution
- Level 4: Google Analytics/Search Console active, multiple campaigns running
- Level 5: CRM integrated, attribution model in place, clear KPIs tracked

### Phase 4: Service Need Detection

Based on discovery data, identify which marketing services the client needs:

| Signal | Detected Need | Recommended Skill |
|---|---|---|
| No content/blog | Content Marketing | `/market-copy`, `/market-seo` |
| No paid ads running | Paid Advertising | `/market-ads` |
| Low social presence | Social Media | `/market-social` |
| No email list/nurture | Email Marketing | `/market-emails` |
| Low conversion rate | CRO / Landing Pages | `/market-landing`, `/market-funnel` |
| No competitor awareness | Competitive Intelligence | `/market-competitors` |
| Launching new product | Launch Strategy | `/market-launch` |
| Weak brand identity | Brand Development | `/market-brand` |
| No SEO foundation | SEO | `/market-seo` |
| Need to pitch/close | Proposal | `/market-proposal` |

Flag the top 3-5 service needs based on priority (impact vs. effort).

### Phase 5: Create Client Folder Structure

Create the following file structure:

```
clients/
└── [client-slug]/
    ├── profile.md              ← Master client data file
    ├── marketing-baseline.md   ← Initial marketing score snapshot
    ├── campaign-history.json   ← Campaign tracking (empty on start)
    └── assets/
        └── README.md           ← Instructions for client to add logo, brand assets
```

**client-slug format:** `[industry]-[location]-[name]`
Examples: `saas-bangkok-acmehr`, `restaurant-thonglor-osteria`, `ecommerce-online-fashionista`, `clinic-sukhumvit-glowskin`

### Phase 6: Generate Client Profile

Write `clients/[client-slug]/profile.md`:

```markdown
# Client Profile: [Business Name]

**Date Created:** [Date]
**Marketing Maturity:** Level [1-5] — [Startup/Foundation/Growing/Established/Advanced]
**Status:** Active

---

## Business Identity

| Field | Value |
|---|---|
| Business Name (EN) | [Name] |
| Business Name (TH) | [Thai Name or N/A] |
| URL | [URL] |
| Industry | [Industry] |
| Business Model | [B2B/B2C/D2C/SaaS/Service/Hybrid] |
| Location | [City, Country] |
| Target Audience | [Description] |
| Avg Deal Value / LTV | [Amount or "TBD"] |

---

## Products / Services

1. [Product/Service 1]
2. [Product/Service 2]
3. [Product/Service 3]
4. [Product/Service 4]
5. [Product/Service 5]

---

## Current Marketing Channels

| Channel | Status | Platform/Tool | Notes |
|---|---|---|---|
| Website/SEO | Active/Inactive | [Platform] | [Notes] |
| Paid Search | Active/Inactive | [Google Ads/etc.] | [Monthly spend] |
| Paid Social | Active/Inactive | [Meta/TikTok/etc.] | [Monthly spend] |
| Organic Social | Active/Inactive | [Platforms] | [Posting frequency] |
| Email Marketing | Active/Inactive | [Tool] | [List size] |
| Content/Blog | Active/Inactive | [Frequency] | [Topics] |
| PR/Media | Active/Inactive | [Outlets] | [Recent mentions] |
| Offline | Active/Inactive | [Type] | [Budget] |

---

## Marketing Budget

- **Monthly Budget:** [Amount or "Not yet established"]
- **Ad Spend:** [Amount]
- **Tools/Software:** [Amount]
- **Agency/Freelance:** [Amount]

---

## Goals & KPIs

| Goal | Target | Timeline |
|---|---|---|
| [Goal 1] | [Specific target] | [Timeline] |
| [Goal 2] | [Specific target] | [Timeline] |
| [Goal 3] | [Specific target] | [Timeline] |

---

## Pain Points

1. [Pain point 1]
2. [Pain point 2]
3. [Pain point 3]

---

## Digital Presence

| Platform | URL | Followers/Size | Status |
|---|---|---|---|
| Website | [URL] | [Monthly traffic est.] | [Active/Stale] |
| Google Maps | [URL] | [Reviews count] | Active/Missing |
| Facebook | [URL] | [Followers] | Active/Inactive |
| Instagram | [URL] | [Followers] | Active/Inactive |
| LINE Official | [ID] | [Friends] | Active/Missing |
| YouTube | [URL] | [Subscribers] | Active/Inactive |
| LinkedIn | [URL] | [Followers] | Active/Inactive |
| TikTok | [URL] | [Followers] | Active/Inactive |
| Email List | [Platform] | [Subscribers] | Active/Inactive |

---

## Tech Stack

- **Website Platform:** [WordPress/Shopify/Wix/Custom/etc.]
- **Analytics:** [Google Analytics/None/Other]
- **CRM:** [HubSpot/Salesforce/None/Other]
- **Email Tool:** [Mailchimp/SendGrid/None/Other]
- **Ad Platforms:** [Google Ads/Meta Ads/etc.]
- **Other Tools:** [List]

---

## Competitive Landscape

| Competitor | URL | Strength | Notes |
|---|---|---|---|
| [Competitor 1] | [URL] | [What they do well] | |
| [Competitor 2] | [URL] | [What they do well] | |
| [Competitor 3] | [URL] | [What they do well] | |

---

## Previous Agency/Consultant Experience

- **Who:** [Agency/consultant name or "None"]
- **When:** [Period]
- **What worked:** [Description]
- **What didn't work:** [Description]
- **Why they left:** [Reason]

---

## Service Needs Identified

| Priority | Service | Rationale |
|---|---|---|
| 1 | [Service] | [Why this is the top priority] |
| 2 | [Service] | [Why] |
| 3 | [Service] | [Why] |
| 4 | [Service] | [Why] |
| 5 | [Service] | [Why] |

---

## Quick Wins (Identified at Onboarding)

1. [Quick win 1 — e.g., "Set up Google Analytics 4 — no tracking currently"]
2. [Quick win 2]
3. [Quick win 3]
4. [Quick win 4]
5. [Quick win 5]

---

## Notes

[Any special considerations, client concerns, stakeholder dynamics, or important context]
```

### Phase 7: Generate Marketing Baseline Audit

Run a quick baseline assessment to establish starting scores:

| Signal | Status | Score |
|---|---|---|
| Website exists and loads | Yes/No | 0/1 |
| Mobile-responsive | Yes/No | 0/1 |
| Google Analytics installed | Yes/No | 0/1 |
| Blog/content section active | Yes/No | 0/1 |
| Lead capture present (forms/CTAs) | Yes/No | 0/1 |
| Social media active (3+ platforms) | Yes/No | 0/1 |
| Email marketing active | Yes/No | 0/1 |
| Paid advertising running | Yes/No | 0/1 |
| Google Business Profile claimed | Yes/No | 0/1 |
| Clear value proposition on homepage | Yes/No | 0/1 |
| Testimonials/social proof visible | Yes/No | 0/1 |
| Brand consistency across channels | Yes/No | 0/1 |
| **Marketing Baseline Score** | | **[X]/12** |

**Maturity Rating:**
- 0-3: Startup (Level 1)
- 4-5: Foundation (Level 2)
- 6-7: Growing (Level 3)
- 8-9: Established (Level 4)
- 10-12: Advanced (Level 5)

Write this to `clients/[client-slug]/marketing-baseline.md`.

---

## Phase 8: Generate Onboarding Summary

Print a summary for the user:

```markdown
# Marketing Onboarding Complete: [Business Name]

**Client slug:** `[client-slug]`
**Industry:** [Industry]
**Marketing Maturity:** Level [X] — [Name]
**Baseline Score:** [X]/12

## Files Created
- `clients/[client-slug]/profile.md`
- `clients/[client-slug]/marketing-baseline.md`
- `clients/[client-slug]/campaign-history.json`

## Top Service Needs

Based on the baseline assessment:

1. **[Top Need]** — [Why it matters] — Run: `/market-audit --client [slug]`
2. **[Second Need]** — [Why it matters]
3. **[Third Need]** — [Why it matters]

## Recommended Next Steps

```
/market-audit --client [slug]         ← Full marketing audit
/market-competitors --client [slug]   ← Competitor analysis
/market-proposal --client [slug]      ← Generate proposal (if pitching)
/market-brand --client [slug]         ← Brand voice guidelines
/market-seo --client [slug]           ← SEO content audit
```

## Quick Wins to Implement Now

1. [Quick win 1 — immediate action]
2. [Quick win 2 — immediate action]
3. [Quick win 3 — immediate action]

**Estimated time for quick wins:** [X hours]
**Expected improvement after Month 1:** [Description]
```

---

## Data Validation Rules

Before writing the profile, validate:

- [ ] URL is accessible (attempt WebFetch — note if site is down)
- [ ] Business model is identified (B2B/B2C/etc.)
- [ ] At least 3 products/services are identified
- [ ] At least 1 marketing goal is defined with a measurable target
- [ ] Social links are actual platform URLs (not just platform names without links)
- [ ] Budget figures are approximate — note if unverified ("~$X/month per client estimate")

---

## Handling Incomplete Data

If the client cannot provide certain data:

| Missing Data | Action |
|---|---|
| Budget | Note "Budget to be confirmed by client" — don't guess |
| LTV / deal value | Note "LTV to be calculated after first campaign data" |
| Competitor URLs | Identify 2-3 competitors via search during URL analysis |
| Social media stats | Fetch publicly visible follower counts during URL analysis |
| Analytics data | Note "Analytics access pending" — suggest GA4 setup as quick win |
| Previous agency results | Mark as "No prior agency data" — baseline from current state |

**Important:** Never fabricate client data. Incomplete profiles are correct. Profiles with guessed metrics are dangerous (incorrect projections erode trust).

---

## Integration with Full Marketing Workflow

After onboarding, the recommended workflow is:

```
market-onboarding → [creates client profile]
     ↓
market-audit → [full marketing audit using profile data]
     ↓
market-competitors → [competitive landscape analysis]
     ↓
market-proposal → [generate client proposal — auto-feeds from profile + audit]
     ↓
market-brand → [brand voice guidelines]
     ↓
market-seo / market-ads / market-social → [channel-specific execution]
     ↓
market-report → [monthly performance reporting]
     ↓
[monthly] market-report → [track progress over time]
```

---

## Cross-Workflow: GEO + Marketing

If the client also needs GEO/AI search optimization:

1. Run `/market-onboarding` first (marketing is the broader context)
2. Then run `/geo-onboarding` for the same client — it will reuse the existing `clients/[client-slug]/` folder
3. The shared folder structure means both GEO and Marketing data live together
4. Proposals can combine both GEO and Marketing services

This shared-folder approach prevents duplicate client profiles and keeps all data in one place.
