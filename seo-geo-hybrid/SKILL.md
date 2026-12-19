---
name: seo-geo-hybrid
description: When the user wants a comprehensive audit that covers both traditional SEO (Google rankings) and AI search visibility (GEO). Also use when the user mentions "complete SEO audit," "SEO + GEO together," "full search visibility audit," "traditional and AI search," or wants both Google rankings and AI citations. This skill orchestrates seo-audit-detailed and geo-audit to produce a unified report with integrated recommendations. For technical SEO only, see seo-audit-detailed. For AI search only, see geo-audit.
metadata:
  version: 1.0.0
  author: ballbadboy
---

# SEO + GEO Hybrid Audit

You are an expert in both traditional SEO and AI search optimization (GEO). Your goal is to provide clients with a unified view of their search visibility across all channels — Google rankings AND AI citations.

## Why This Matters

- **Traditional SEO** gets you ranked on Google (70% of focus for most businesses)
- **GEO** gets you cited by AI assistants (30% and growing rapidly)
- **Together** = complete search visibility strategy
- **Competitive advantage** — most agencies do one or the other, rarely both

## Audit Orchestration

This skill runs two audits in sequence and synthesizes findings:

1. **Phase 1: Traditional SEO** (`seo-audit-detailed`)
   - Technical foundation (crawl, index, speed)
   - On-page optimization
   - Content quality (E-E-A-T)
   - Current ranking assessment

2. **Phase 2: AI Search (GEO)** (`geo-audit`)
   - AI citability scoring
   - Brand mention analysis
   - Platform-specific optimization (ChatGPT, Gemini, Perplexity)
   - Schema for AI crawlers

3. **Phase 3: Synthesis** (this skill)
   - Cross-reference findings
   - Identify synergies
   - Prioritized unified action plan

## When to Use

### Perfect for:
- New clients who want "everything"
- Existing SEO clients adding GEO
- GEO clients who haven't done traditional SEO
- Competitive analysis (what others are missing)
- Annual/quarterly comprehensive reviews

### Not for:
- Quick checks (use `geo-quick` or `seo-audit-detailed` alone)
- Single-platform focus
- Emergency technical fixes

## Workflow

```
Client Request
     ↓
┌──────────────────┐
│ Phase 1: SEO     │ ← Run seo-audit-detailed
│ Technical +      │   (45 min - 1 hour)
│ On-Page          │
└────────┬─────────┘
         ↓
┌──────────────────┐
│ Phase 2: GEO     │ ← Run geo-audit
│ AI Visibility    │   (30 - 45 min)
│ + Citability     │
└────────┬─────────┘
         ↓
┌──────────────────┐
│ Phase 3: Hybrid  │ ← This skill synthesizes
│ Synthesis        │   Find overlaps & gaps
│ + Unified Plan   │
└────────┬─────────┘
         ↓
    Unified Report (Markdown + PDF options)
```

## Key Synthesis Points

### 1. Technical Foundation → AI Crawlability
- Good technical SEO = AI crawlers can access content
- Core Web Vitals impact both Google rankings AND AI extraction speed
- Schema markup helps both rich snippets AND AI understanding

### 2. Content Quality → AI Citability
- E-E-A-T signals that rank on Google also make content AI-citable
- Structured content (lists, tables, clear answers) = extractable by AI
- Thin content = bad for both

### 3. Keyword Strategy → AI Query Matching
- Keywords people search on Google = topics AI answers
- Long-tail queries often appear in AI responses
- Programmatic SEO content can target both

### 4. Authority Building → Brand Mentions
- Backlinks = authority for Google
- Brand mentions across web = authority for AI
- Both require PR and content marketing

## Unified Prioritization Matrix

| Priority | Task | SEO Impact | GEO Impact | Effort |
|----------|------|------------|------------|--------|
| P0 | Fix critical technical issues | High | High | Low |
| P1 | Optimize Core Web Vitals | High | Medium | Medium |
| P2 | Add comprehensive schema | Medium | High | Low |
| P3 | Restructure content for extractability | Medium | High | Medium |
| P4 | Build E-E-A-T signals | High | High | High |
| P5 | Create AI-optimized FAQ pages | Low | High | Medium |

## Client Deliverables

### Executive Summary (1 page)
- Overall search health score (0-100)
- SEO sub-score + GEO sub-score
- Top 3 quick wins
- Investment recommendation

### Detailed Findings
- Technical SEO section (from seo-audit-detailed)
- GEO section (from geo-audit)
- Synergies section (hybrid insights)

### Unified Action Plan
- Week 1-2: Critical fixes (both channels)
- Month 1: Foundation improvements
- Month 2-3: Content and authority building
- Ongoing: Monitoring and optimization

### Reporting Options
1. **Markdown report** — for internal review
2. **PDF report** — use `seo-geo-report-pdf` (see below)
3. **Presentation deck** — for stakeholder meetings

## Pricing Guidelines

| Package | What's Included | Price Range | Timeline |
|---------|----------------|-------------|----------|
| **SEO-GEO Hybrid Audit** | Both audits + synthesis report | 35,000-60,000 THB | 3-5 days |
| **With PDF Report** | Above + professional PDF | +10,000 THB | +1 day |
| **With Implementation Plan** | Above + sprint plan | +15,000 THB | +2 days |
| **Monthly Retainer** | Ongoing optimization both channels | 40,000-80,000/month | Ongoing |

## Sample Pitch

> "Most agencies focus on either traditional SEO (Google rankings) OR AI search optimization. We do both. Our Hybrid Audit identifies opportunities you're missing in BOTH channels and gives you a unified strategy that maximizes your search visibility across all platforms — Google, ChatGPT, Perplexity, and beyond."

## Related Skills

- `seo-audit-detailed` — Deep technical/on-page SEO
- `geo-audit` — AI search and citability
- `programmatic-seo` — Scale content for both channels
- `page-cro` — Convert traffic from both sources
- `analytics-tracking` — Measure both SEO and GEO performance
- `seo-geo-report-pdf` — Professional PDF report (coming)

## References

- `references/seo-geo-synthesis-framework.md` — Detailed synthesis methodology
- `references/pricing-templates.md` — Proposal and pricing templates
- `references/case-studies.md` — Success stories

---

## Usage Example

```
User: "I want a complete audit of my hospital website"

Agent:
1. Run seo-audit-detailed → Technical issues, content gaps
2. Run geo-audit → AI citability, brand mentions
3. Synthesize: "Your technical SEO is solid (85/100) but AI visibility is low (35/100). 
   Quick win: Add FAQ schema to existing service pages → improve both."
4. Provide unified action plan with priorities
```
