---
name: geo
description: >
  GEO-first SEO analysis tool. Optimizes websites for AI-powered search engines
  (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews) while maintaining
  traditional SEO foundations. Performs full GEO audits, citability scoring,
  AI crawler analysis, llms.txt generation, brand mention scanning, platform-specific
  optimization, schema markup, technical SEO, content quality (E-E-A-T), and
  client-ready GEO report generation. Use when user says "geo", "seo", "audit",
  "AI search", "AI visibility", "optimize", "citability", "llms.txt", "schema",
  "brand mentions", "GEO report", or any URL for analysis.
---

# GEO-SEO Analysis Tool — Claude Code Skill (February 2026)

> **Philosophy:** GEO-first, SEO-supported. AI search is eating traditional search.
> This tool optimizes for where traffic is going, not where it was.

---

## Quick Reference

| Command | What It Does |
|---------|-------------|
| `/geo audit <url>` | Full GEO + SEO audit with parallel subagents |
| `/geo page <url>` | Deep single-page GEO analysis |
| `/geo citability <url>` | Score content for AI citation readiness |
| `/geo crawlers <url>` | Check AI crawler access (robots.txt analysis) |
| `/geo llmstxt <url>` | Analyze or generate llms.txt file |
| `/geo brands <url>` | Scan brand mentions across AI-cited platforms |
| `/geo platforms <url>` | Platform-specific optimization (ChatGPT, Perplexity, Google AIO) |
| `/geo schema <url>` | Detect, validate, and generate structured data |
| `/geo technical <url>` | Traditional technical SEO audit |
| `/geo content <url>` | Content quality and E-E-A-T assessment |
| `/geo report <url>` | Generate client-ready GEO deliverable |
| `/geo report-pdf <url>` | Generate professional PDF report with charts and scores |
| `/geo quick <url>` | 60-second GEO visibility snapshot |

---

## Market Context (Why GEO Matters)

| Metric | Value | Source |
|--------|-------|--------|
| GEO services market (2025) | $850M-$886M | Yahoo Finance / Superlines |
| Projected GEO market (2031) | $7.3B (34% CAGR) | Industry analysts |
| AI-referred sessions growth | +527% (Jan-May 2025) | SparkToro |
| AI traffic conversion vs organic | 4.4x higher | Industry data |
| Google AI Overviews reach | 1.5B users/month, 200+ countries | Google |
| ChatGPT weekly active users | 900M+ | OpenAI |
| Perplexity monthly queries | 500M+ | Perplexity |
| Gartner: search traffic drop by 2028 | -50% | Gartner |
| Marketers investing in GEO | Only 23% | Industry surveys |
| Brand mentions vs backlinks for AI | 3x stronger correlation | Ahrefs (Dec 2025) |

---

## Orchestration Logic

### Full Audit (`/geo audit <url>`)

**Phase 1: Discovery**
1. Fetch homepage + robots.txt + llms.txt **พร้อมกัน** (3 parallel requests)
2. Detect business type (SaaS, Local, E-commerce, Publisher, Agency, Other)
3. Extract key pages from sitemap.xml or internal links — **default 15 pages** (50 with `--deep`/`--full`)
4. Fetch pages in **batches of 5** (parallel), 0.3s between batches

**Phase 2: Subagent Delegation — Staggered Launch**

> Subagents 3+5 launch IMMEDIATELY after step 1 (homepage ready).
> Subagents 1+4 launch after first batch (5 pages) completes.
> Subagent 2 launches ONLY with `--brands` or `--full` flag.

| Subagent | File | Launch | Responsibility |
|----------|------|--------|---------------|
| geo-ai-visibility | `geo/agents/geo-ai-visibility.md` | After batch 1 | AI citability scoring, passage analysis |
| geo-platform-analysis | `geo/agents/geo-platform-analysis.md` | After batch 1 | ChatGPT / Perplexity / Google AIO readiness |
| geo-technical | `geo/agents/geo-technical.md` | **Early (homepage)** | AI crawler access, llms.txt, meta tags |
| geo-content | `geo/agents/geo-content.md` | After batch 1 | Content quality, E-E-A-T signals |
| geo-schema | `geo/agents/geo-schema.md` | **Early (homepage)** | Schema detection, validation, generation |

**Phase 3: Synthesis (Sequential)**
1. Collect all subagent reports
2. Calculate composite GEO Score (0-100)
3. Generate prioritized action plan
4. Output client-ready report

### Quick Snapshot (`/geo quick <url>`)

**Purpose:** 60-second GEO visibility snapshot — ใช้ดูภาพรวมเร็วสำหรับ presales หรือ triage

**Fetches (3 requests max):**
1. Homepage HTML (`<url>`)
2. `<url>/robots.txt`
3. `<url>/llms.txt`

**8 Quick Checks (จาก 3 fetches ข้างบน — ไม่ launch subagents):**

| # | Check | วิธีตรวจ | ✅ Pass | ❌ Fail |
|---|-------|---------|--------|--------|
| 1 | Schema Markup | หา `<script type="application/ld+json">` ใน HTML | มี JSON-LD ≥1 ชิ้น | ไม่มี structured data |
| 2 | AI Crawler Access | เช็ค robots.txt สำหรับ GPTBot, Google-Extended, Anthropic, PerplexityBot | Allow ≥3 bots | Block ≥2 bots |
| 3 | llms.txt | เช็คว่า `/llms.txt` มีอยู่ (HTTP 200) | มี llms.txt | ไม่มี (404) |
| 4 | Meta Tags | title + meta description + OG tags ครบ | ครบทั้ง 3 | ขาด ≥1 |
| 5 | HTTPS | URL scheme เป็น https + ไม่ redirect ไป http | HTTPS valid | HTTP only หรือ mixed |
| 6 | Mobile Viewport | มี `<meta name="viewport">` | มี viewport tag | ไม่มี |
| 7 | Content Structure | มี H1, heading hierarchy ไม่ข้าม level, มี paragraphs | H1 + hierarchy ถูก | ไม่มี H1 หรือ hierarchy เสีย |
| 8 | Page Size | HTML size < 3MB, ไม่มี render-blocking มากเกิน | < 3MB | ≥ 3MB |

**Quick Score:**
- นับจำนวน Pass ÷ 8 × 100 = **Quick GEO Score (0-100)**
- ให้ verdict: 7-8 Pass = 🟢 Good, 5-6 = 🟡 Moderate, 3-4 = 🟠 Below Average, 0-2 = 🔴 Critical

**Output Format (Inline):**
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  GEO QUICK SNAPSHOT — example.com
  Score: 5/8 (63%) 🟡 Moderate
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ✅ Schema Markup    — Organization + LocalBusiness
  ❌ AI Crawlers      — GPTBot blocked, PerplexityBot blocked
  ❌ llms.txt         — Not found
  ✅ Meta Tags        — Title + Description + OG present
  ✅ HTTPS            — Valid SSL
  ✅ Mobile Viewport  — Present
  ✅ Content Structure — H1 present, hierarchy OK
  ❌ Page Size        — 3.8MB (too large)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Top 3 Quick Wins:
  1. Unblock AI crawlers in robots.txt
  2. Add llms.txt to site root
  3. Reduce page size (compress images)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  → Run /geo audit for full analysis
```

**Optional save:** `/geo quick <url> --save` → บันทึกเป็น `GEO-QUICK-SNAPSHOT.md`

---

### Scoring Methodology

| Category | Weight | Measured By |
|----------|--------|-------------|
| AI Citability & Visibility | 25% | Passage scoring, answer block quality, AI crawler access |
| Brand Authority Signals | 20% | Mentions on Reddit, YouTube, Wikipedia, LinkedIn; entity presence |
| Content Quality & E-E-A-T | 20% | Expertise signals, original data, author credentials |
| Technical Foundations | 15% | SSR, Core Web Vitals, crawlability, mobile, security |
| Structured Data | 10% | Schema completeness, JSON-LD validation, rich result eligibility |
| Platform Optimization | 10% | Platform-specific readiness (Google AIO, ChatGPT, Perplexity) |

---

## Business Type Detection

Analyze homepage for patterns:

| Type | Signals |
|------|---------|
| **SaaS** | Pricing page, "Sign up", "Free trial", "/app", "/dashboard", API docs |
| **Local Service** | Phone number, address, "Near me", Google Maps embed, service area |
| **E-commerce** | Product pages, cart, "Add to cart", price elements, product schema |
| **Publisher** | Blog, articles, bylines, publication dates, article schema |
| **Agency** | Portfolio, case studies, "Our services", client logos, testimonials |
| **Other** | Default — apply general GEO best practices |

Adjust recommendations based on detected type. Local businesses need LocalBusiness schema and Google Business Profile optimization. SaaS needs SoftwareApplication schema and comparison page strategy. E-commerce needs Product schema and review aggregation.

---

## Sub-Skills (10 Specialized Components)

| # | Skill | Directory | Purpose |
|---|-------|-----------|---------|
| 1 | geo-audit | `skills/geo-audit/` | Full audit orchestration and scoring |
| 2 | geo-citability | `skills/geo-citability/` | Passage-level AI citation readiness |
| 3 | geo-crawlers | `skills/geo-crawlers/` | AI crawler access and robots.txt |
| 4 | geo-llmstxt | `skills/geo-llmstxt/` | llms.txt standard analysis and generation |
| 5 | geo-brand-mentions | `skills/geo-brand-mentions/` | Brand presence on AI-cited platforms |
| 6 | geo-platform-optimizer | `skills/geo-platform-optimizer/` | Platform-specific AI search optimization |
| 7 | geo-schema | `skills/geo-schema/` | Structured data for AI discoverability |
| 8 | geo-technical | `skills/geo-technical/` | Technical SEO foundations |
| 9 | geo-content | `skills/geo-content/` | Content quality and E-E-A-T |
| 10 | geo-report | `skills/geo-report/` | Client-ready deliverable generation |

---

## Subagents (5 Parallel Workers)

| Agent | File | Skills Used |
|-------|------|-------------|
| geo-ai-visibility | `agents/geo-ai-visibility.md` | geo-citability, geo-crawlers, geo-llmstxt, geo-brand-mentions |
| geo-platform-analysis | `agents/geo-platform-analysis.md` | geo-platform-optimizer |
| geo-technical | `agents/geo-technical.md` | geo-technical |
| geo-content | `agents/geo-content.md` | geo-content |
| geo-schema | `agents/geo-schema.md` | geo-schema |

---

## Output Files

All commands generate structured output:

| Command | Output File |
|---------|------------|
| `/geo audit` | `GEO-AUDIT-REPORT.md` |
| `/geo page` | `GEO-PAGE-ANALYSIS.md` |
| `/geo citability` | `GEO-CITABILITY-SCORE.md` |
| `/geo crawlers` | `GEO-CRAWLER-ACCESS.md` |
| `/geo llmstxt` | `llms.txt` (ready to deploy) |
| `/geo brands` | `GEO-BRAND-MENTIONS.md` |
| `/geo platforms` | `GEO-PLATFORM-OPTIMIZATION.md` |
| `/geo schema` | `GEO-SCHEMA-REPORT.md` + generated JSON-LD |
| `/geo technical` | `GEO-TECHNICAL-AUDIT.md` |
| `/geo content` | `GEO-CONTENT-ANALYSIS.md` |
| `/geo report` | `GEO-CLIENT-REPORT.md` (presentation-ready) |
| `/geo report-pdf` | `GEO-REPORT.pdf` (professional PDF with charts) |
| `/geo quick` | Inline summary (or `GEO-QUICK-SNAPSHOT.md` with `--save`) |

---

## PDF Report Generation

The `/geo report-pdf <url>` command generates a professional, branded PDF report:

### How It Works
1. Run the full audit or individual analyses first
2. Collect all scores and findings into a JSON structure
3. Execute the PDF generator: `python3 ~/.claude/skills/geo/scripts/generate_pdf_report.py data.json GEO-REPORT.pdf`

### What the PDF Includes
- **Cover page** with GEO score gauge visualization
- **Score breakdown** with color-coded bar charts
- **AI Platform Readiness** dashboard with horizontal bar chart
- **Crawler Access** status table with color-coded Allow/Block
- **Key Findings** categorized by severity (Critical/High/Medium/Low)
- **Prioritized Action Plan** (Quick Wins, Medium-Term, Strategic)
- **Methodology & Glossary** appendix

### Workflow
1. First run `/geo audit <url>` to collect all data
2. Then run `/geo report-pdf <url>` to generate the PDF
3. The tool will compile audit data into JSON, then generate the PDF
4. Output: `GEO-REPORT.pdf` in the current directory

---

## Quality Gates

- **Crawl limit:** Default **15 pages** — use `--deep` or `--full` for 50 pages
- **Batch fetch:** 5 pages concurrent per batch
- **Timeout:** **15 seconds** per page fetch
- **Rate limiting:** **0.3 seconds between batches** (not per page)
- **Brand mentions:** Skipped by default — use `--brands` or `--full` to include
- **Robots.txt:** Always respect, always check
- **Duplicate detection:** Skip pages with >80% content similarity

---

## Quick Start Examples

```
# Full GEO audit of a website
/geo audit https://example.com

# Check if AI bots can see your site
/geo crawlers https://example.com

# Score a specific page for AI citability
/geo citability https://example.com/blog/best-article

# Generate an llms.txt file for your site
/geo llmstxt https://example.com

# Get a 60-second visibility snapshot
/geo quick https://example.com

# Generate a client-ready report
/geo report https://example.com
```


---

## Auto-Evolution Protocol (MANDATORY)

**This skill participates in the agency-wide self-learning system.**
**Follow `~/.claude/skills/_evolution/auto-learn.md` for the full protocol.**

### BEFORE starting work:
1. Read `~/.claude/skills/_evolution/memory.md` — apply Critical Rules
2. Read `~/.claude/skills/_evolution/patterns/what-works.md` — use proven patterns
3. Read `~/.claude/skills/_evolution/patterns/anti-patterns.md` — avoid known failures

### AFTER completing work:
1. Update `~/.claude/skills/_evolution/engagement-counter.md` — increment counter, log this engagement
2. If bugs/lessons/patterns discovered → append to appropriate file in `~/.claude/skills/_evolution/`
3. If counter hits 10-interval → auto-generate mini-retrospective
4. If counter hits 30-interval → propose self-improvement to user
