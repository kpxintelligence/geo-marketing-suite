# AI Search Optimization — GEO Best Practices 2025-2026

**Last verified:** 2026-03-09
**Source:** Training data (May 2025 cutoff) — ⚠️ Run `/knowledge-updater --trends` for latest

---

## AI Search Landscape

### Major AI Search Platforms

| Platform | How It Works | Citation Style |
|---|---|---|
| **Google AI Overviews** | AI-generated summary at top of SERP | Cites sources with links inline |
| **ChatGPT (with Search)** | Bing-powered web search + GPT synthesis | Numbered citations with URLs |
| **Perplexity AI** | Multi-source synthesis with citation focus | Heavy inline citations, source cards |
| **Google Gemini** | Google Search integration + Gemini model | Knowledge Graph + web citations |
| **Bing Copilot** | Bing Search + GPT-4 synthesis | Numbered footnote citations |
| **Claude** | No built-in web search (as of May 2025) | Training knowledge only |

---

## AI Crawler Landscape

### Known AI Crawlers

| Bot | Owner | User-Agent | Purpose |
|---|---|---|---|
| GPTBot | OpenAI | `GPTBot/1.0` | ChatGPT training + search |
| ChatGPT-User | OpenAI | `ChatGPT-User` | Real-time ChatGPT browsing |
| Google-Extended | Google | `Google-Extended` | Gemini training (separate from Googlebot) |
| Googlebot | Google | `Googlebot` | Standard search + AI Overviews |
| PerplexityBot | Perplexity | `PerplexityBot` | Perplexity AI search |
| ClaudeBot | Anthropic | `ClaudeBot` | Claude training data |
| Bytespider | ByteDance | `Bytespider` | TikTok AI features |
| CCBot | Common Crawl | `CCBot` | Open dataset (feeds many AI models) |
| Applebot-Extended | Apple | `Applebot-Extended` | Apple Intelligence features |
| Meta-ExternalAgent | Meta | `Meta-ExternalAgent` | Meta AI features |
| Amazonbot | Amazon | `Amazonbot` | Alexa AI features |

### Recommended robots.txt Strategy
```
# Allow all AI crawlers for maximum visibility
User-agent: GPTBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Applebot-Extended
Allow: /

# Block if desired (training only, not search)
# User-agent: CCBot
# Disallow: /
```

### Meta Tag Controls
```html
<!-- Allow AI indexing -->
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">

<!-- Block specific AI use (optional) -->
<meta name="robots" content="noai, noimageai">
```

---

## llms.txt Standard

### What is llms.txt?
A proposed standard (llmstxt.org) that helps AI systems understand website structure, similar to robots.txt but for content discovery.

### Format
```
# [Site Name]

> [One-line description of the site]

## About
[Brief description of the organization]

## Key Pages
- [Page Title](URL): Brief description
- [Page Title](URL): Brief description

## Services
- [Service 1](URL): Description
- [Service 2](URL): Description

## FAQ
- [FAQ Page](URL): Common questions and answers

## Contact
- [Contact Page](URL)
```

### Placement
- URL: `https://example.com/llms.txt`
- Also consider: `https://example.com/.well-known/llms.txt`

---

## Content Structure for AI Citation

### What AI Systems Prefer to Cite

1. **Direct answer format** — Question-answer structure
2. **Specific facts** — Numbers, dates, prices, statistics
3. **Structured data** — Tables, lists, step-by-step
4. **Expert attribution** — Content authored by named experts
5. **Recency signals** — Date-stamped, regularly updated
6. **Unique information** — Not duplicated across many sites
7. **Comprehensive coverage** — Topic thoroughly covered

### Content Patterns That Get Cited

#### Pattern 1: Definition + Context
```
## What is [Term]?
[Term] is [clear 1-2 sentence definition]. [Additional context sentence].
[Specific example or data point].
```

#### Pattern 2: Comparison Table
```
## [A] vs [B]: Key Differences
| Feature | [A] | [B] |
|---|---|---|
| Price | $X | $Y |
| Best for | [use case] | [use case] |
```

#### Pattern 3: Step-by-Step Process
```
## How to [Do Something] (Step-by-Step)
1. **[Step 1]:** [Specific instruction]
2. **[Step 2]:** [Specific instruction]
3. **[Step 3]:** [Specific instruction]
```

#### Pattern 4: FAQ with Schema
```
## Frequently Asked Questions

**Q: [Specific question as people would ask it]?**
A: [Direct, concise answer]. [Supporting detail]. [Source/credential].
```

#### Pattern 5: Statistics Block
```
## [Topic] Statistics ([Year])
- [Metric 1]: [Value] ([source])
- [Metric 2]: [Value] ([source])
- [Metric 3]: [Value] ([source])
```

---

## E-E-A-T for AI Search

### How AI Evaluates E-E-A-T

| Signal | What AI Looks For | How to Optimize |
|---|---|---|
| **Experience** | First-person accounts, case studies, "we did X" | Share real experiences, before/after |
| **Expertise** | Author credentials, domain-specific knowledge | Author bios, credentials, qualifications |
| **Authoritativeness** | External citations, backlinks, brand mentions | Get cited by others, build entity |
| **Trustworthiness** | Contact info, HTTPS, privacy policy, reviews | Complete NAP, verified profiles |

### Entity Optimization for AI Knowledge Graph

AI systems build entity profiles from:
1. **Wikipedia/Wikidata** — Primary entity source
2. **Google Knowledge Panel** — Business entity
3. **LinkedIn** — Professional entity
4. **Crunchbase** — Business entity
5. **Social profiles** — Entity verification via `sameAs`
6. **Schema.org** — Structured entity data

### Building Entity for AI
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Company Name",
  "alternateName": "ชื่อบริษัท",
  "sameAs": [
    "https://www.wikidata.org/wiki/Q123456",
    "https://en.wikipedia.org/wiki/Company_Name",
    "https://www.linkedin.com/company/companyname",
    "https://www.facebook.com/companyname",
    "https://www.crunchbase.com/organization/companyname"
  ],
  "knowsAbout": [
    "GEO optimization",
    "AI search visibility",
    "Schema markup",
    "Thai digital marketing"
  ]
}
```

---

## Platform-Specific Strategies

### Google AI Overviews
- Triggered by informational queries
- Prefers content that directly answers questions
- Uses existing Google Search ranking signals
- Rich snippets/featured snippets content often used
- **Action:** Optimize for featured snippets first

### ChatGPT Web Search
- Uses Bing index
- Cites pages that directly answer the query
- Prefers well-structured, authoritative pages
- **Action:** Ensure content is indexed in Bing, structured clearly

### Perplexity AI
- Heaviest citation user — cites 5-10 sources per answer
- Prefers pages with specific data points
- Favors recent content (recency bias)
- **Action:** Include dates, statistics, specific facts

### Google Gemini
- Leverages Google Knowledge Graph heavily
- Entity-focused — strong entities get more citations
- **Action:** Build entity via schema, sameAs, Google Business Profile

### Bing Copilot
- Uses Bing index + GPT synthesis
- Follows Bing ranking signals
- **Action:** Submit to Bing Webmaster Tools, optimize for Bing

---

## Citability Score Factors

### High Citability Signals
| Factor | Weight | How to Improve |
|---|---|---|
| Content structure | High | Use headers, lists, tables |
| Factual density | High | Include specific numbers, data |
| Author authority | High | Named experts with credentials |
| Recency | Medium | Date stamps, regular updates |
| Uniqueness | Medium | Original research, proprietary data |
| Schema markup | Medium | Complete JSON-LD implementation |
| Domain authority | Medium | Backlinks, brand mentions |
| Readability | Medium | Clear language, short paragraphs |
| Media richness | Low-Medium | Images with alt text, video |
| Page speed | Low | Under 3s load time |

### Low Citability Signals (Anti-patterns)
- Thin content (under 300 words)
- Duplicate content across pages
- No author attribution
- No dates/timestamps
- Heavy ads/popups
- Blocked AI crawlers
- No schema markup
- Vague claims without evidence

---

## GEO Score Benchmarks

### Industry Averages (Estimated)

| Industry | Avg GEO Score | Top 10% Score |
|---|---|---|
| Healthcare/Medical | 35-45 | 70+ |
| Hotels/Hospitality | 40-50 | 75+ |
| Real Estate | 30-40 | 65+ |
| Beauty/Aesthetics | 25-35 | 60+ |
| E-commerce | 45-55 | 80+ |
| SaaS/Tech | 50-60 | 85+ |
| Local Services | 20-30 | 55+ |
| Restaurants | 30-40 | 65+ |

⚠️ These are estimated ranges from training data. Use actual audit data for accurate benchmarks.

### Score Improvement Timeline
| Timeframe | Expected Improvement | Key Actions |
|---|---|---|
| Week 1 (Quick Wins) | +5-15 points | Schema, llms.txt, robots.txt |
| Month 1 | +15-25 points | Technical fixes, content structure |
| Month 2-3 | +25-40 points | Content creation, entity building |
| Month 4-6 | +35-50 points | Authority building, citations |

---

## Multimodal AI Search

### Image Optimization for AI
- Descriptive file names (`botox-injection-bangkok-clinic.jpg`)
- Alt text with keywords (Thai + English)
- Schema `ImageObject` markup
- High resolution (AI can analyze image content)
- Before/After galleries (with proper consent)

### Video Optimization for AI
- YouTube (Google's AI uses YouTube content)
- Schema `VideoObject` markup
- Transcripts/captions (AI reads these)
- Descriptive titles and descriptions
- Timestamps/chapters for long videos

---

## Voice Search Optimization

### How People Ask AI Assistants
- Conversational tone: "Hey Google, where's a good clinic near me?"
- Question format: "What's the best hotel in Phuket?"
- Comparison: "Which is better, Botox or filler?"
- Price queries: "How much does a condo in Bangkok cost?"

### Optimization
- FAQ content matching conversational queries
- Speakable schema for key content
- Local SEO (near me queries)
- Quick, direct answers in first paragraph
