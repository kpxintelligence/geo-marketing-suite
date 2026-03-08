---
name: geo-competitor
description: Competitor intelligence agent for GEO analysis. Given a client URL or business type, finds top competitors in the same niche, fetches their schema markup, compares GEO signals, and produces a gap analysis showing what the client is missing. Ideal for pitching new clients or showing improvement opportunities.
allowed-tools:
  - WebFetch
  - Bash
  - Write
  - Read
  - Glob
---

# GEO Competitor Intelligence Skill

## Purpose

Find competitors in the client's niche, compare their GEO signals, and identify gaps the client can exploit. This is the most powerful sales tool: showing a client exactly what their competitors are doing better.

---

## Workflow

### Step 1: Identify Competitors

If a URL is provided, fetch the homepage to detect business type and location. Then find competitors via:

1. Search for `"[business type] [city]"` — e.g., "stem cell clinic Bangkok", "fine dining Thonglor"
2. Use Brave Search to find top 5 organic results
3. Exclude directories, review sites (TripAdvisor, Google Maps listings)
4. Target: actual business websites of direct competitors

If no URL — ask the user: "What type of business and city?"

### Step 2: Audit Each Competitor's GEO Signals

For each competitor URL, fetch and extract:

| Signal | How to Check | Score (0-2) |
|---|---|---|
| Schema.org markup | Look for `<script type="application/ld+json">` | 0=none, 1=basic, 2=rich |
| Schema type accuracy | Correct @type for business? | 0=wrong, 1=generic, 2=specific |
| `sameAs` links | Social + directory links present? | 0=none, 1=some, 2=5+ |
| `aggregateRating` | Review count + rating in schema? | 0=none, 1=yes |
| `knowsAbout` / keywords | GEO keyword signals present? | 0=none, 1=yes |
| llms.txt | `/llms.txt` exists? | 0=no, 1=yes |
| AI crawler access | robots.txt allows GPTBot/ClaudeBot? | 0=blocked, 1=allowed |
| FAQ content | FAQ page or schema present? | 0=none, 1=yes |

**Total: 0–14 points per competitor**

### Step 3: Compare Against Client

Score the client website using the same rubric. Then produce:

**Gap Table:**
```
| Signal              | Client | Competitor 1 | Competitor 2 | Competitor 3 |
|---------------------|--------|--------------|--------------|--------------|
| Schema Type         | ❌      | ✅            | ✅            | ✅            |
| aggregateRating     | ❌      | ✅            | ❌            | ✅            |
| sameAs (5+ links)   | ❌      | ✅            | ✅            | ✅            |
| llms.txt            | ❌      | ❌            | ❌            | ❌            |
| AI Crawlers OK      | ✅      | ✅            | ❌            | ✅            |
| FAQ Schema          | ❌      | ✅            | ❌            | ❌            |
```

### Step 4: Output Report

Generate `competitor-analysis-[client-slug].md`:

```markdown
# GEO Competitor Analysis: [Client Name]
**Business Type:** [Type]
**Location:** [City]
**Date:** [Date]

## GEO Score Comparison

| Business | GEO Score | Schema | AI Access | Reviews | FAQs |
|---|---|---|---|---|---|
| **[Client]** | [X]/14 | ... | ... | ... | ... |
| [Competitor 1] | [X]/14 | ... | ... | ... | ... |
| [Competitor 2] | [X]/14 | ... | ... | ... | ... |

## Critical Gaps (Client is Missing, Competitors Have)

1. **[Gap 1]** — [Description + how to fix]
2. **[Gap 2]** — [Description + how to fix]

## Opportunities (Nobody Has These Yet)

1. **llms.txt** — None of the competitors have this. First-mover advantage.
2. **[Other gap]** — [Opportunity]

## Quick Win Recommendations

[Top 3 actions the client can take this week to leapfrog competitors]
```

---

## Sales Pitch Mode

If invoked with `--pitch` flag or user says "สร้าง pitch":
- Lead with the most dramatic gap: "Your top competitor has 847 Google reviews in their schema. You have 0."
- Frame every gap as lost revenue, not just a technical issue
- Include estimated effort: "This fix takes 30 minutes and could put you ahead of 3 of 5 competitors"
