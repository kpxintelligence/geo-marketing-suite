---
name: geo-monitor
description: GEO citation monitoring agent. Checks whether a client's business is being cited by AI systems (ChatGPT, Perplexity, Gemini). Simulates AI queries for the client's niche, records citation presence/absence, and tracks changes over time. Produces a monthly citation report with trend data.
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
  - WebFetch
---

# GEO Citation Monitor Skill

## Purpose

Measure whether GEO optimization work is producing results. After implementing schema, FAQ content, llms.txt, and E-E-A-T improvements — clients need to see that AI systems are actually citing their business more often. This skill simulates AI search queries and records citation presence to track progress over time.

---

## Core Concept: Citation Monitoring vs. Rank Tracking

Traditional SEO tracks keyword rankings in Google. GEO monitoring tracks:
1. **Citation presence**: Does the business appear in AI-generated answers?
2. **Citation context**: How is the business described when cited?
3. **Citation triggers**: Which queries trigger citations?
4. **Citation trend**: Is citation frequency increasing over time?

---

## Workflow

### Step 1: Load Client Profile

Read the client profile from:
```
clients/[client-slug]/profile.md
```

If no profile exists, ask the user:
- Business name
- Business type and domain
- Primary location (city)
- Top 3-5 services/products
- Target keywords

### Step 2: Generate AI Query Set

Create a set of 20 queries that potential customers would ask AI systems. These mirror real user behavior across different query types:

#### Query Types:

**Type 1: Direct Brand Queries (5 queries)**
- "Tell me about [Business Name]"
- "What is [Business Name] in [City]?"
- "Is [Business Name] reputable?"
- "Review of [Business Name]"
- "[Business Name] [City] — what do they offer?"

**Type 2: Category Queries (8 queries)**
- "Best [business type] in [city]"
- "Top [business type] Bangkok"
- "Recommended [business type] Thailand"
- "What should I look for in a [business type]?"
- "How much does [service] cost in [city]?"
- "Is [service] safe in Thailand?"
- "What certifications should a [business type] have?"
- "[Service] vs [alternative service] — which is better?"

**Type 3: Problem-Solving Queries (7 queries)**
- "Where can I get [specific treatment] in Bangkok?"
- "I'm looking for [service] near [landmark]"
- "Which [city] [business type] accepts [language]-speaking clients?"
- "What is the best [business type] for [specific need]?"
- "[Symptom/need] — what type of treatment is available in Thailand?"
- "How to find a reliable [business type] in Thailand?"
- "[Business type] Thailand — what should I expect?"

### Step 3: Simulate Queries via Perplexity

Use WebFetch to query Perplexity's API or web interface with each query. For each query:

1. Fetch Perplexity results for the query
2. Search the response text for:
   - Business name (exact match)
   - Business URL domain
   - Business address or location phrase
   - Any unique identifiers

3. Record:
   - **Cited**: Business mentioned (with context snippet)
   - **Not cited**: Business not found in response
   - **Indirect**: Business category mentioned but not the specific business

**Note:** Direct API access to ChatGPT/Gemini/Perplexity is limited. Alternative approach: use Brave Search to find Perplexity result pages cached or indexed, or document which queries the client SHOULD be appearing in.

### Step 4: Analyze Citation Gaps

For queries where the business is NOT cited, identify why:

| Likely Gap | Evidence | Fix |
|---|---|---|
| No brand entity recognition | Not in any results | Add sameAs, Wikipedia, more external mentions |
| Wrong schema type | Generic business schema | Update to domain-specific @type |
| No FAQ for this query type | Query is a question, no FAQ content | Add FAQ content for this question pattern |
| Competitor has richer schema | Competitor cited instead | Check what competitor schema has that client lacks |
| No content for this topic | Query topic not covered on site | Create content page for this topic |
| AI crawlers blocked | robots.txt blocking | Fix AI crawler access |

### Step 5: Generate Citation Report

Create file: `clients/[client-slug]/citation-report-[YYYY-MM].md`

```markdown
# GEO Citation Report: [Business Name]
**Report Date:** [Month Year]
**Queries Tested:** 20
**Monitoring Period:** [Start Date] – [End Date]

---

## Citation Summary

| Metric | This Month | Last Month | Change |
|---|---|---|---|
| Queries Tested | 20 | 20 | — |
| Direct Citations | [X] | [X] | [+/-X] |
| Indirect Citations | [X] | [X] | [+/-X] |
| Not Cited | [X] | [X] | [+/-X] |
| **Citation Rate** | **[X]%** | **[X]%** | **[+/-X]%** |

---

## Citation Wins (Business Was Cited)

### Query: "[Query text]"
**AI Response Excerpt:** "[Quoted excerpt showing business citation]"
**Citation Type:** Direct brand mention
**Platform:** Perplexity / ChatGPT / Gemini

[Repeat for each cited query]

---

## Citation Gaps (Business Not Cited — Competitor Was)

### Query: "[Query text]"
**Who Was Cited Instead:** [Competitor name]
**Why They Were Cited:** [Schema/content advantage]
**Fix:** [Specific action to capture this citation]

[Repeat for each gap]

---

## Trend Analysis

[Month-over-month change narrative. E.g., "Citation rate improved from 25% to 40% after adding FAQ schema in February."]

### What Worked
- [Specific change that improved citations]

### What Didn't Move
- [Changes made last month that haven't improved citations yet]

---

## Recommended Actions for Next Month

1. **[Priority 1]** — [Action] — Expected impact: [Citation gain estimate]
2. **[Priority 2]** — [Action]
3. **[Priority 3]** — [Action]

---

## Query Log (Full Results)

| # | Query | Cited? | Platform | Citation Context |
|---|---|---|---|---|
| 1 | "[Query]" | ✅/❌ | Perplexity | "[Excerpt or None]" |
| 2 | "[Query]" | ✅/❌ | Perplexity | "[Excerpt or None]" |
[...all 20 queries]
```

### Step 6: Save Historical Data

Append this month's summary to:
```
clients/[client-slug]/citation-history.json
```

Format:
```json
{
  "history": [
    {
      "month": "2025-01",
      "queries_tested": 20,
      "direct_citations": 3,
      "indirect_citations": 2,
      "not_cited": 15,
      "citation_rate": 0.15
    },
    {
      "month": "2025-02",
      "queries_tested": 20,
      "direct_citations": 6,
      "indirect_citations": 3,
      "not_cited": 11,
      "citation_rate": 0.30
    }
  ]
}
```

This enables trend charting and demonstrates ROI to clients.

---

## Scheduled Monitoring

This skill is designed to be run monthly. Set up with the `mcp__scheduled-tasks__create_scheduled_task` tool:

```
Schedule: 0 9 1 * * (1st of every month at 9am)
Task: Run geo-monitor for all active clients
```

Or invoke manually: `/geo-monitor --client [slug]`

---

## Interpreting Results

| Citation Rate | Interpretation |
|---|---|
| 0-10% | Critical: Business is nearly invisible to AI systems |
| 11-25% | Poor: AI systems rarely cite this business |
| 26-50% | Developing: GEO signals are building. Continue optimization. |
| 51-75% | Good: Business is regularly cited for relevant queries |
| 76-100% | Excellent: Business is a top source for AI citations in its niche |

**Expected progression** after GEO optimization:
- Month 1 (baseline): 5-15% citation rate
- Month 3 (after schema + FAQ): 20-35% citation rate
- Month 6 (after content + E-E-A-T): 35-55% citation rate
- Month 12 (after brand authority): 50-70% citation rate

---

## Limitations and Transparency

- AI system responses vary — the same query can produce different answers each time
- Perplexity, ChatGPT, and Gemini each have different training data and retrieval methods
- Citation rate is an approximation, not a precise measurement
- Always note limitations clearly in client reports to manage expectations
