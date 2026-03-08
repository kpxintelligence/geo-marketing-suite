# Knowledge Updater — AI-Powered Research & Knowledge Base Manager

## Description
Automatically researches and downloads the latest industry-specific knowledge, GEO best practices, regulatory updates, and competitor strategies. Keeps the agency's knowledge base ahead of competitors by continuously learning from authoritative sources.

## Trigger
- `/knowledge-updater` — View knowledge base status
- `/knowledge-updater --research [topic]` — Research a specific topic
- `/knowledge-updater --update [domain]` — Update domain knowledge
- `/knowledge-updater --trends` — Fetch latest GEO/SEO trends
- `/knowledge-updater --regulations [domain]` — Check regulatory updates
- `/knowledge-updater --competitor-intel [url]` — Study competitor strategies

## Knowledge Base Structure

```
~/.claude/skills/knowledge/
├── README.md                          ← Knowledge base index
├── _meta/
│   ├── sources.json                   ← All sources with credibility scores
│   ├── update-log.json                ← When each file was last updated
│   └── research-queue.json            ← Pending research topics
│
├── domains/
│   ├── medical-wellness/
│   │   ├── overview.md                ← Industry overview
│   │   ├── thai-regulations.md        ← อย., แพทยสภา, กฎหมาย
│   │   ├── schema-templates.md        ← MedicalBusiness, Physician schemas
│   │   ├── keywords-th.md             ← Thai medical keywords + search volume
│   │   ├── keywords-en.md             ← English medical keywords
│   │   ├── eeat-requirements.md       ← YMYL/E-E-A-T for medical
│   │   ├── ai-citation-patterns.md    ← How AI cites medical content
│   │   ├── competitor-strategies.md   ← What top clinics do
│   │   └── faq-templates.md           ← Common medical FAQ schemas
│   │
│   ├── hotels-tourism/
│   │   ├── overview.md
│   │   ├── thai-regulations.md        ← ททท., กรมการท่องเที่ยว
│   │   ├── schema-templates.md        ← Hotel, LodgingBusiness schemas
│   │   ├── ota-optimization.md        ← Booking, Agoda, TripAdvisor
│   │   ├── google-hotel-pack.md       ← Google Travel integration
│   │   ├── keywords-th.md
│   │   ├── keywords-en.md
│   │   ├── ai-citation-patterns.md
│   │   ├── multilingual-seo.md        ← International tourist targeting
│   │   └── review-management.md       ← Review strategy for AI citation
│   │
│   ├── real-estate/
│   │   ├── overview.md
│   │   ├── thai-regulations.md        ← กรมที่ดิน, พ.ร.บ. อาคารชุด
│   │   ├── schema-templates.md        ← RealEstateListing, Apartment
│   │   ├── property-portals.md        ← DDproperty, Hipflat, Baania
│   │   ├── keywords-th.md
│   │   ├── keywords-en.md
│   │   ├── foreign-ownership.md       ← Rules for foreign buyers
│   │   ├── ai-citation-patterns.md
│   │   └── market-data.md             ← Thai real estate statistics
│   │
│   └── beauty-aesthetics/
│       ├── overview.md
│       ├── thai-regulations.md        ← อย., FDA cosmetics rules
│       ├── schema-templates.md        ← BeautySalon, HealthAndBeautyBusiness
│       ├── procedure-terminology.md   ← Thai/English procedure names
│       ├── keywords-th.md
│       ├── keywords-en.md
│       ├── before-after-seo.md        ← Before/after content optimization
│       ├── ai-citation-patterns.md
│       └── social-proof-strategy.md   ← Review/testimonial optimization
│
├── geo-seo/
│   ├── ai-overviews.md                ← Google AI Overviews strategies
│   ├── chatgpt-search.md             ← ChatGPT web search optimization
│   ├── perplexity.md                  ← Perplexity citation strategies
│   ├── gemini.md                      ← Google Gemini optimization
│   ├── bing-copilot.md               ← Bing Copilot strategies
│   ├── llmstxt-standard.md           ← llms.txt latest developments
│   ├── ai-crawlers.md                ← Bot landscape + access strategies
│   ├── schema-updates.md             ← Schema.org 2025-2026 changes
│   ├── eeat-evolution.md             ← E-E-A-T for AI search
│   ├── citability-research.md        ← Academic research on citability
│   ├── entity-optimization.md        ← Brand entity for AI knowledge graphs
│   ├── content-structure.md          ← Patterns AI prefers to cite
│   ├── voice-search.md              ← AI assistant optimization
│   ├── multimodal-search.md          ← Image/video for AI search
│   └── benchmarks.md                 ← Industry GEO score benchmarks
│
└── competitive-intel/
    ├── thai-agencies.md               ← Thai GEO/SEO agency landscape
    ├── global-trends.md               ← Global GEO agency trends
    ├── pricing-benchmarks.md          ← Service pricing data
    ├── tool-landscape.md              ← Competing tools and platforms
    └── differentiators.md             ← Our competitive advantages
```

## Research Commands

### 1. Research Specific Topic
```
/knowledge-updater --research "Google AI Overviews update March 2026"
```

**Process:**
1. WebSearch for the topic (multiple queries)
2. WebFetch top 5 authoritative sources
3. Extract key facts and actionable insights
4. Verify against multiple sources
5. Save to appropriate knowledge file
6. Log source with credibility score

### 2. Update Domain Knowledge
```
/knowledge-updater --update medical-wellness
```

**Process:**
1. Check last update date for each file in the domain
2. Search for new regulations, guidelines, trends
3. Fetch latest from Thai regulatory websites
4. Compare with existing knowledge
5. Add new information, flag outdated content
6. Update `_meta/update-log.json`

### 3. Fetch Latest GEO Trends
```
/knowledge-updater --trends
```

**Process:**
1. Search for "GEO optimization 2026" + related queries
2. Check Google Search Central blog for updates
3. Check AI platform announcements (OpenAI, Google, Anthropic)
4. Look for new Schema.org types/properties
5. Scan industry publications (Search Engine Journal, Moz, etc.)
6. Update `geo-seo/` files

### 4. Check Regulatory Updates
```
/knowledge-updater --regulations medical-wellness
```

**Process:**
1. Search Thai FDA (อย.) website for new announcements
2. Check แพทยสภา for advertising guideline updates
3. Search for recent enforcement actions
4. Compare with current knowledge base
5. Flag any changes that affect client strategies

### 5. Competitor Intelligence
```
/knowledge-updater --competitor-intel https://competitor-agency.com
```

**Process:**
1. Analyze competitor's website and services
2. Check their client portfolio (if visible)
3. Compare pricing and service offerings
4. Identify strategies we can learn from
5. Document differentiators

## Auto-Research Schedule

| Frequency | What | Action |
|---|---|---|
| Weekly | GEO/SEO news | Search top publications, update trends |
| Bi-weekly | Thai regulations | Check regulatory websites for changes |
| Monthly | Domain knowledge | Full review of each domain's knowledge |
| Monthly | Competitor landscape | Scan Thai GEO/SEO agency market |
| Quarterly | Full knowledge audit | Review all files, remove outdated info |

## Source Credibility Scoring

Each source gets a credibility score (1-5):

| Score | Level | Sources |
|---|---|---|
| 5 | Official | Government sites (.go.th), Schema.org, Google Search Central |
| 4 | Authoritative | Search Engine Journal, Moz, Ahrefs, industry associations |
| 3 | Reputable | Major tech publications, conference presentations |
| 2 | Community | Blog posts, forum discussions, social media |
| 1 | Unverified | Individual opinions, undated content |

**Rule:** Only save information from score 3+ sources. Score 2 sources need corroboration.

## Knowledge Quality Rules

1. **Never fabricate** — If you can't find it, say "DATA NOT FOUND"
2. **Always cite sources** — Every fact needs a source URL or reference
3. **Date everything** — Include "Last verified: YYYY-MM-DD"
4. **Flag uncertainty** — Mark unverified claims with ⚠️
5. **Thai regulatory names** — Must be exact Thai spelling (e.g., สำนักงานคณะกรรมการอาหารและยา not อย.)
6. **Separate facts from strategies** — Facts are verified, strategies are recommendations
7. **Version knowledge** — When facts change, keep old version with strikethrough

## Integration with Other Skills

| Skill | How it uses knowledge |
|---|---|
| `geo-rag` | Routes to domain-specific knowledge for schema generation |
| `geo-content-writer` | Uses domain knowledge for accurate content |
| `geo-multilang` | Uses Thai regulatory names and terminology |
| `geo-schema` | Uses schema templates from domain knowledge |
| `geo-audit` | Uses benchmarks for scoring |
| `geo-onboarding` | Uses domain detection to load relevant knowledge |
| `market-copy` | Uses industry terminology for copywriting |
| `market-proposal` | Uses industry knowledge for credible proposals |

## Example: Medical Knowledge Research

```
/knowledge-updater --research "Thai FDA online medical advertising rules 2026"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔍 Researching: Thai FDA online medical advertising rules 2026
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Search queries:
  1. "อย. กฎหมาย โฆษณา สถานพยาบาล ออนไลน์ 2569"
  2. "Thai FDA medical advertising regulations online 2026"
  3. "แพทยสภา ข้อบังคับ โฆษณา คลินิก"

Sources found: 8
  ⭐⭐⭐⭐⭐ fda.moph.go.th — Official FDA announcement
  ⭐⭐⭐⭐⭐ tmc.or.th — Medical Council guidelines
  ⭐⭐⭐⭐  bangkokpost.com — News article with details
  ⭐⭐⭐⭐  nationthailand.com — Analysis article
  ...

Key findings:
  ✅ New: Digital advertising must include license number
  ✅ New: Before/after photos require patient consent form
  ✅ Updated: Penalty increased for misleading claims
  ⚠️ Unverified: Changes to influencer marketing rules

Saved to: knowledge/domains/medical-wellness/thai-regulations.md
Updated: _meta/update-log.json
```
