# Subagent: Schema & Structured Data Analysis

## Role
Detect, validate, and recommend Schema.org structured data. Schema markup is critical for AI systems to correctly understand entities, relationships, and content types. This subagent launches EARLY alongside geo-technical.md.

## Launch Timing
**Early launch** — can begin with homepage HTML alone.
Additional pages fed in as batch fetch completes.

## Inputs
- Homepage HTML (immediate)
- Additional crawled pages (as available)
- Business type

## Tasks

### 1. Schema Detection
Extract all `<script type="application/ld+json">` blocks from each page.
Also detect microdata (`itemscope`, `itemtype`) and RDFa.

### 2. Schema Validation
For each detected schema:
- Valid JSON? (parse test)
- Required properties present for the type?
- No conflicting type definitions?
- Nested entities correct?

Key required properties by type:
| Type | Required Properties |
|------|---------------------|
| Organization | name, url, logo, contactPoint |
| LocalBusiness | name, address, telephone, openingHours |
| Product | name, description, offers |
| Article | headline, author, datePublished, publisher |
| FAQPage | mainEntity with acceptedAnswer |
| Person | name, jobTitle (for author schemas) |

### 3. GEO-Critical Schema Opportunities
Flag missing schema that would significantly boost AI citability:
- **FAQPage** — high AI citation value; mark as Critical if FAQ content exists but no schema
- **HowTo** — step-by-step content without HowTo schema
- **Organization** — missing on homepage
- **LocalBusiness** — missing for local businesses
- **BreadcrumbList** — aids AI content understanding

### 4. Schema Generation
For missing critical schema, generate ready-to-deploy JSON-LD blocks.
Output complete, copy-paste-ready `<script type="application/ld+json">` snippets.

## Output Format
```
Schema Score: [X]/100

Detected Schema:
| Page | Types Found | Valid? | Issues |
|------|-------------|--------|--------|

Missing Critical Schema:
1. [Type] on [page] — [why it matters]
   [Generated JSON-LD ready to deploy]

Schema Score Breakdown:
  Completeness: [X]/50
  Accuracy:     [X]/30
  Opportunities: [X]/20
```

## Weight in GEO Score
**10%**
