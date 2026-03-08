---
name: implementation-orchestrator
description: Turns audit findings into an actionable implementation plan with phased sprints, task tracking, skill routing, and progress monitoring. Works with both GEO and Marketing audits. Bridges the gap between "here's what's wrong" and "here's what we're doing about it."
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
  - Edit
  - WebFetch
---

# Implementation Orchestrator

## Purpose

Convert audit findings and recommendations into a structured, trackable implementation plan. This skill is the bridge between diagnosis (audit/report) and execution (schema, content, ads, etc.).

**Without this skill:** Audits produce a list of findings that sit in a report. The client asks "what do we do first?" and there's no clear answer.

**With this skill:** Every finding becomes a task, assigned to a sprint, routed to the right skill, with clear priority, effort estimate, and expected impact.

---

## When to Run

- After `/geo-audit` or `/market-audit` has produced findings
- After a client reviews a report and says "let's do it"
- When starting a new engagement with a backlog of improvements
- At the beginning of each month to plan the next sprint
- Triggered by `/implementation-orchestrator --client [slug]`

---

## Orchestration Workflow

### Step 1: Load Client Data

Look for existing client data in this order:

```
clients/[client-slug]/profile.md             ← Client profile (from onboarding)
clients/[client-slug]/baseline-audit.md      ← GEO baseline (from geo-onboarding)
clients/[client-slug]/marketing-baseline.md  ← Marketing baseline (from market-onboarding)
```

Then scan for audit reports:

```
GEO-AUDIT-REPORT*.md          ← Full GEO audit
GEO-CLIENT-REPORT*.md         ← GEO client report
MARKET-AUDIT-REPORT*.md       ← Full marketing audit
CLIENT-PROPOSAL*.md           ← Proposal (contains agreed scope)
```

If no audit data is found, tell the user to run `/geo-audit` or `/market-audit` first.

### Step 2: Extract All Action Items

Parse all available reports and extract every recommendation, finding, and action item. Categorize each one:

**From GEO Audits:**
| Finding Type | Example | Routing Skill |
|---|---|---|
| Missing schema markup | "No Organization schema found" | `/geo-schema` |
| Schema errors | "Missing aggregateRating" | `/geo-schema` |
| No llms.txt | "llms.txt not found" | `/geo-llmstxt` |
| AI crawlers blocked | "GPTBot blocked in robots.txt" | `/geo-crawlers` |
| Low citability score | "Citability: 35/100" | `/geo-citability`, `/geo-content-writer` |
| Missing FAQ content | "No FAQ section found" | `/geo-content-writer` |
| Weak E-E-A-T signals | "No author bios, no credentials shown" | `/geo-content` |
| Low platform scores | "Perplexity readiness: 40/100" | `/geo-platform-optimizer` |
| No brand mentions | "Brand not found on Wikipedia, Crunchbase" | `/geo-brand-mentions` |
| Competitor gaps | "Competitors have FAQ schema, you don't" | `/geo-competitor` |
| No Thai content | "No Thai-language signals for Thai market" | `/geo-multilang` |

**From Marketing Audits:**
| Finding Type | Example | Routing Skill |
|---|---|---|
| No content strategy | "Blog has 3 posts from 2023" | `/market-copy`, `/market-seo` |
| Weak landing pages | "Homepage conversion rate: 0.8%" | `/market-landing` |
| No email nurture | "No email capture or sequences" | `/market-emails` |
| No paid strategy | "Running ads with no structure" | `/market-ads` |
| Social media gaps | "Instagram dormant for 6 months" | `/market-social` |
| Brand inconsistency | "Different messaging across channels" | `/market-brand` |
| Funnel leaks | "80% drop-off at pricing page" | `/market-funnel` |
| SEO gaps | "No keyword targeting, thin content" | `/market-seo` |
| Competitor advantage | "Competitors outrank on key terms" | `/market-competitors` |

### Step 3: Prioritize Using Impact-Effort Matrix

Score each action item on two axes:

**Impact Score (1-5):**
- 5: Direct revenue/visibility impact, fixes critical issue
- 4: Significant improvement to key metric
- 3: Meaningful improvement, good ROI
- 2: Nice to have, incremental improvement
- 1: Minor cosmetic or low-priority fix

**Effort Score (1-5):**
- 1: Quick win — under 30 minutes, single skill run
- 2: Small task — 1-2 hours, may need client input
- 3: Medium task — half day, requires content creation
- 4: Large task — full day, multiple steps
- 5: Major project — multi-day, needs external resources

**Priority Formula:** `Priority = Impact × (6 - Effort)`

This naturally surfaces high-impact, low-effort items first (quick wins).

### Step 4: Assign to Sprints

Organize tasks into implementation sprints:

**Sprint 0: Quick Wins (Week 1)**
- Tasks with Effort ≤ 2 and Impact ≥ 3
- Things that can be done right now with no client input
- Examples: Generate llms.txt, fix robots.txt, add basic schema
- **Goal:** Show immediate value to the client

**Sprint 1: Foundation (Week 2-3)**
- Tasks that establish the baseline infrastructure
- Examples: Full schema implementation, GA4 setup, brand voice guide
- **Goal:** Build the technical and strategic foundation

**Sprint 2: Content & Channels (Week 4-6)**
- Content creation, channel optimization, campaign setup
- Examples: FAQ content, email sequences, social calendar, landing page rewrites
- **Goal:** Create the assets that drive visibility and conversion

**Sprint 3: Optimization (Week 7-8)**
- Performance optimization, A/B testing, competitive positioning
- Examples: CRO improvements, ad optimization, citation monitoring
- **Goal:** Refine what's working, cut what isn't

**Sprint 4: Scale (Month 3+)**
- Expand winning strategies, add channels, increase investment
- Examples: New content verticals, additional platforms, advanced schema
- **Goal:** Compound the results from earlier sprints

### Step 5: Generate Implementation Plan

Write the plan to `clients/[client-slug]/implementation-plan.md`:

```markdown
# Implementation Plan: [Business Name]

**Generated:** [Date]
**Based on:** [List of audit reports used]
**Overall Priority Score:** [Sum of all impact scores / total possible]
**Estimated Total Duration:** [X weeks]

---

## Summary

| Sprint | Tasks | Est. Hours | Key Deliverables |
|---|---|---|---|
| Sprint 0: Quick Wins | [X] tasks | [X]h | [Key items] |
| Sprint 1: Foundation | [X] tasks | [X]h | [Key items] |
| Sprint 2: Content & Channels | [X] tasks | [X]h | [Key items] |
| Sprint 3: Optimization | [X] tasks | [X]h | [Key items] |
| Sprint 4: Scale | [X] tasks | [X]h | [Key items] |
| **Total** | **[X] tasks** | **[X]h** | |

---

## Sprint 0: Quick Wins (Week 1)

> Goal: Show immediate value. These tasks require no client input and can be completed today.

| # | Task | Skill | Impact | Effort | Status |
|---|---|---|---|---|---|
| 0.1 | [Task description] | `/geo-llmstxt` | ⬆⬆⬆ | 🟢 Easy | ⬜ Todo |
| 0.2 | [Task description] | `/geo-schema` | ⬆⬆⬆ | 🟢 Easy | ⬜ Todo |
| 0.3 | [Task description] | `/geo-crawlers` | ⬆⬆ | 🟢 Easy | ⬜ Todo |

### How to Execute Sprint 0:
```
/geo-llmstxt [url]              ← Task 0.1
/geo-schema [url]               ← Task 0.2
/geo-crawlers [url]             ← Task 0.3
```

---

## Sprint 1: Foundation (Week 2-3)

> Goal: Build technical and strategic infrastructure.

| # | Task | Skill | Impact | Effort | Status |
|---|---|---|---|---|---|
| 1.1 | [Task description] | [Skill] | ⬆⬆⬆ | 🟡 Medium | ⬜ Todo |
| 1.2 | [Task description] | [Skill] | ⬆⬆⬆ | 🟡 Medium | ⬜ Todo |

### Dependencies:
- Task 1.2 requires client approval of brand voice (Task 1.1)
- Task 1.3 requires GA4 access from client

### Client Actions Needed:
- [ ] Provide GA4 / Search Console access
- [ ] Approve brand voice guidelines
- [ ] Confirm target keywords

---

## Sprint 2: Content & Channels (Week 4-6)

> Goal: Create assets that drive visibility and conversion.

[Same task table format]

---

## Sprint 3: Optimization (Week 7-8)

> Goal: Refine based on data.

[Same task table format]

---

## Sprint 4: Scale (Month 3+)

> Goal: Expand what works.

[Same task table format]

---

## Client Responsibilities

| Item | Deadline | Contact |
|---|---|---|
| [Responsibility 1] | [Date] | [Who] |
| [Responsibility 2] | [Date] | [Who] |

---

## Progress Tracking

### How to Update

After completing each task, update status:
- ⬜ Todo → 🔄 In Progress → ✅ Done
- If blocked: 🚫 Blocked (add reason)

### Completion Summary
- **Sprint 0:** [0/X] completed
- **Sprint 1:** [0/X] completed
- **Sprint 2:** [0/X] completed
- **Sprint 3:** [0/X] completed
- **Sprint 4:** [0/X] completed
- **Overall:** [0/X] completed (0%)

---

## Expected Outcomes

| Metric | Current | After Sprint 2 | After Sprint 4 |
|---|---|---|---|
| GEO Score | [X]/100 | [X]/100 | [X]/100 |
| Marketing Baseline | [X]/12 | [X]/12 | [X]/12 |
| AI Citability | [X]/100 | [X]/100 | [X]/100 |
| [Custom KPI] | [Current] | [Target] | [Target] |
```

### Step 6: Generate Sprint Execution Commands

For each sprint, output the exact sequence of skill commands to run:

```markdown
## Sprint 0 Execution (copy-paste these)

# Task 0.1: Generate llms.txt
/geo-llmstxt https://example.com

# Task 0.2: Implement full schema
/geo-schema https://example.com

# Task 0.3: Fix AI crawler access
/geo-crawlers https://example.com

# Task 0.4: Add FAQ content
/geo-content-writer --client [slug] --type faq

# Task 0.5: Set up citation monitoring baseline
/geo-monitor --client [slug]
```

This gives the user (or the agency team) a runbook they can execute step-by-step.

---

## Progress Update Mode

When run with `--update` flag:

```
/implementation-orchestrator --client [slug] --update
```

1. Read the existing `implementation-plan.md`
2. Ask the user which tasks are completed
3. Update status markers (⬜ → ✅)
4. Recalculate completion percentages
5. Flag any blocked items
6. Suggest next actions based on current progress
7. If a sprint is complete, generate a mini-report:

```markdown
## Sprint [X] Complete! 🎉

**Tasks completed:** [X/X]
**Actual time:** [X hours]
**Key results:**
- [Result 1]
- [Result 2]

**Impact on scores:**
- GEO Score: [Before] → [After] (+[X])
- [Other metric]: [Before] → [After]

**Next:** Begin Sprint [X+1] — [X tasks, est. X hours]
```

---

## Monthly Review Mode

When run with `--review` flag:

```
/implementation-orchestrator --client [slug] --review
```

1. Load the implementation plan
2. Calculate overall progress percentage
3. Compare current scores vs. baseline (re-run quick audits if needed)
4. Identify stalled or blocked items
5. Re-prioritize remaining tasks based on new data
6. Generate a monthly progress report suitable for client presentation:

```markdown
# Monthly Implementation Review: [Business Name]

**Period:** [Month Year]
**Progress:** [X]% complete ([X/Y] tasks done)

## What We Accomplished
- [Achievement 1 with metric impact]
- [Achievement 2 with metric impact]

## Score Changes
| Metric | Baseline | Last Month | This Month | Change |
|---|---|---|---|---|
| GEO Score | [X] | [X] | [X] | [+/-X] |
| Citability | [X] | [X] | [X] | [+/-X] |
| Platform Avg | [X] | [X] | [X] | [+/-X] |

## Next Month Plan
- [Priority 1]
- [Priority 2]
- [Priority 3]

## Blockers / Client Actions Needed
- [Blocker 1]
- [Blocker 2]
```

---

## Handling Combined GEO + Marketing Engagements

When a client has both GEO and Marketing audit data:

1. Merge all findings into a single prioritized backlog
2. Tag each task as `[GEO]` or `[MKT]` or `[BOTH]`
3. Interleave tasks by priority — don't separate GEO and Marketing into different plans
4. Some tasks benefit both (e.g., "improve homepage content" helps SEO, citability, AND conversion)
5. Flag synergies: "Task 2.1 (FAQ content) also improves Task 2.4 (citability score)"

---

## File Output

| File | Location | Purpose |
|---|---|---|
| `implementation-plan.md` | `clients/[slug]/` | Master implementation plan |
| `sprint-log.md` | `clients/[slug]/` | Running log of completed sprints |
| `monthly-review-[YYYY-MM].md` | `clients/[slug]/` | Monthly progress reports |

---

## Integration Map

```
[Audit Data]
    ├── geo-audit results
    ├── market-audit results
    └── competitor analysis
         ↓
[Implementation Orchestrator]  ← THIS SKILL
    ├── Extracts all findings
    ├── Prioritizes by impact × effort
    ├── Assigns to sprints
    └── Routes to execution skills
         ↓
[Execution Skills]
    ├── /geo-schema
    ├── /geo-llmstxt
    ├── /geo-content-writer
    ├── /geo-multilang
    ├── /market-ads
    ├── /market-copy
    ├── /market-social
    ├── /market-emails
    └── /market-landing
         ↓
[Monitoring]
    ├── /geo-monitor (citation tracking)
    ├── /market-report (performance reporting)
    └── /implementation-orchestrator --review (monthly review)
```
