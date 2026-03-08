---
name: skill-evolution
description: Continuous learning and improvement system for the entire skill ecosystem. Captures lessons from every engagement, tracks bugs, runs quarterly code reviews, and evolves skills based on real-world usage. The agency's institutional memory.
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
  - Edit
  - Grep
---

# Skill Evolution — Learning & Continuous Improvement System

## Purpose

Make the agency smarter over time. Every client engagement produces insights — what worked, what broke, what was slow, what clients loved. This skill captures those insights, stores them in a structured knowledge base, and periodically improves the actual skill code and SKILL.md files based on accumulated experience.

**Without this:** You make the same mistakes twice. Skills never improve. Bug fixes are ad-hoc.
**With this:** The agency compounds knowledge. Each client makes the system better for the next one.

---

## Three Improvement Loops

```
┌─────────────────────────────────────────────────────┐
│  Loop 1: IMMEDIATE (Bug/Issue)                       │
│  Trigger: Bug found during work                      │
│  Action: Log → Fix → Test → Update memory            │
│  Time: Minutes                                       │
├─────────────────────────────────────────────────────┤
│  Loop 2: PER-ENGAGEMENT (Retrospective)              │
│  Trigger: Client engagement milestone or completion  │
│  Action: Retrospective → Extract lessons → Update KB │
│  Time: End of each engagement phase                  │
├─────────────────────────────────────────────────────┤
│  Loop 3: QUARTERLY (System Review)                   │
│  Trigger: Every 3 months                             │
│  Action: Review all skills → Analyze patterns →      │
│          Refactor code → Update SKILL.md files       │
│  Time: Quarterly (Jan, Apr, Jul, Oct)                │
└─────────────────────────────────────────────────────┘
```

---

## Knowledge Base Structure

All learning data lives in a central location accessible by all skills:

```
~/.claude/skills/_evolution/
├── memory.md                  ← Master index of all learnings
├── bugs/
│   ├── bug-log.md             ← All bugs with status
│   └── [YYYY-MM-DD]-[slug].md ← Individual bug reports
├── lessons/
│   ├── lessons-index.md       ← All lessons categorized
│   └── [YYYY-MM-DD]-[slug].md ← Individual lesson reports
├── retrospectives/
│   └── [YYYY-MM-DD]-[client].md ← Per-engagement retrospectives
├── quarterly/
│   └── [YYYY-QX]-review.md   ← Quarterly review reports
├── patterns/
│   ├── what-works.md          ← Proven patterns and best practices
│   ├── anti-patterns.md       ← Things that fail and why
│   └── client-preferences.md  ← Common client requests/preferences
└── changelog.md               ← Every change made to skills via this system
```

---

## Commands

### 1. Log a Bug — `/skill-evolution --bug`

When you encounter a bug during any skill execution:

**Prompt for:**
1. Which skill? (e.g., `geo-audit`, `market-report-pdf`)
2. What happened? (observed behavior)
3. What was expected? (correct behavior)
4. Severity: Critical (blocks work) / High (wrong output) / Medium (cosmetic) / Low (minor)
5. Steps to reproduce (if known)

**Creates:** `~/.claude/skills/_evolution/bugs/[YYYY-MM-DD]-[short-slug].md`

```markdown
# Bug Report: [Short Description]

**Date:** [Date]
**Skill:** [skill-name]
**Severity:** [Critical/High/Medium/Low]
**Status:** Open → Fixed → Verified

## Observed Behavior
[What happened]

## Expected Behavior
[What should have happened]

## Steps to Reproduce
1. [Step 1]
2. [Step 2]

## Root Cause
[Filled after investigation]

## Fix Applied
- **File:** [path]
- **Change:** [description of fix]
- **Date Fixed:** [date]

## Prevention
[What to change in process/code to prevent recurrence]
```

**Then immediately:**
1. Investigate the root cause
2. Apply the fix to the relevant skill file
3. Update bug status to "Fixed"
4. Add prevention note
5. Log the fix in `changelog.md`
6. Update `memory.md` if it's a pattern worth remembering

### 2. Log a Lesson — `/skill-evolution --lesson`

After noticing something useful during any engagement:

**Prompt for:**
1. Category: Workflow / Output Quality / Client Feedback / Performance / Integration
2. Skill(s) involved
3. What was learned
4. Recommended action (change code / update SKILL.md / note for reference)

**Creates entry in** `~/.claude/skills/_evolution/lessons/lessons-index.md`:

```markdown
| Date | Category | Skill | Lesson | Action | Status |
|---|---|---|---|---|---|
| [Date] | [Cat] | [Skill] | [Lesson summary] | [Action needed] | [Pending/Applied] |
```

**Lesson categories and examples:**

| Category | Example Lesson |
|---|---|
| **Workflow** | "Running geo-schema before geo-audit wastes time — audit should come first" |
| **Output Quality** | "Clients prefer bullet points over paragraphs in executive summaries" |
| **Client Feedback** | "Thai clients want ภาษาทางการ (formal Thai) in reports, not casual" |
| **Performance** | "WebFetch on large sites takes >30s — add timeout handling" |
| **Integration** | "market-proposal doesn't read from profile.md yet — manual copy needed" |
| **Thai Language** | "Sathu font needs +3pt vs Helvetica — already applied in PDF scripts" |
| **PDF Reports** | "A4 works better than US Letter for Thai clients" |

### 3. Run Retrospective — `/skill-evolution --retro [client-slug]`

After completing a major engagement phase (e.g., Sprint 0 done, or full audit delivered):

**Auto-scan:**
1. Read `clients/[slug]/profile.md` — what type of client
2. Read `clients/[slug]/implementation-plan.md` — what was planned
3. Read `clients/[slug]/comms-log.md` — any feedback noted
4. Scan for any generated reports — what was delivered

**Generate retrospective:**

```markdown
# Engagement Retrospective: [Client Name]

**Date:** [Date]
**Phase:** [Sprint 0 / Full Audit / Monthly Report / etc.]
**Skills Used:** [List of skills invoked]

---

## What Went Well
1. [Thing that worked — be specific]
2. [Thing that worked]
3. [Thing that worked]

## What Didn't Go Well
1. [Problem encountered — be specific about impact]
2. [Problem encountered]

## What Was Surprising
1. [Unexpected finding or client reaction]

## Time Analysis
| Skill | Expected Time | Actual Time | Notes |
|---|---|---|---|
| [Skill 1] | [X min] | [X min] | [Fast/slow because...] |
| [Skill 2] | [X min] | [X min] | |

## Client Feedback (if any)
- [Direct quotes or paraphrased feedback]

## Lessons Extracted
1. **[Lesson]** → Action: [What to change] → Skill: [Which skill]
2. **[Lesson]** → Action: [What to change] → Skill: [Which skill]

## Improvements to Apply
| # | Improvement | Skill | Priority | Status |
|---|---|---|---|---|
| 1 | [Description] | [Skill] | [High/Med/Low] | Pending |
| 2 | [Description] | [Skill] | [High/Med/Low] | Pending |
```

**Then:** Automatically add extracted lessons to `lessons-index.md` and patterns to `what-works.md` or `anti-patterns.md`.

### 4. Quarterly Review — `/skill-evolution --quarterly`

Run every 3 months (or when user triggers it). This is the big improvement cycle.

**Phase A: Data Collection**

1. Read all entries from `bugs/bug-log.md` since last quarter
2. Read all entries from `lessons/lessons-index.md` since last quarter
3. Read all retrospectives from `retrospectives/`
4. Scan all skill SKILL.md files for consistency
5. Check `changelog.md` for what's been modified

**Phase B: Pattern Analysis**

Look for recurring patterns across bugs and lessons:

```markdown
## Pattern Analysis — [Quarter]

### Most Reported Issues (Top 5)
| # | Pattern | Count | Affected Skills | Root Cause |
|---|---|---|---|---|
| 1 | [Pattern] | [X] times | [Skills] | [Cause] |
| 2 | [Pattern] | [X] times | [Skills] | [Cause] |

### Most Successful Patterns (Top 5)
| # | Pattern | Impact | Frequency |
|---|---|---|---|
| 1 | [Pattern] | [Impact description] | Used in [X] engagements |

### Skill Usage Frequency
| Skill | Times Used | Bugs | Lessons | Health |
|---|---|---|---|---|
| geo-audit | [X] | [X] | [X] | 🟢/🟡/🔴 |
| market-proposal | [X] | [X] | [X] | 🟢/🟡/🔴 |

### Cross-Skill Integration Issues
- [Integration gap 1]
- [Integration gap 2]
```

**Phase C: Code Improvement Plan**

Based on patterns, generate a prioritized improvement plan:

```markdown
## Quarterly Improvement Plan — [Quarter]

### Critical Fixes (Do Now)
| # | Skill | File | Change | Reason |
|---|---|---|---|---|
| 1 | [Skill] | [File path] | [What to change] | [X bugs, Y lessons] |

### Enhancements (This Quarter)
| # | Skill | Change | Expected Impact |
|---|---|---|---|
| 1 | [Skill] | [Enhancement] | [Impact] |

### SKILL.md Updates
| # | Skill | Section | Change | Reason |
|---|---|---|---|---|
| 1 | [Skill] | [Section] | [Add/modify/remove] | [Lesson reference] |

### New Skills to Create
| # | Skill Name | Purpose | Based on |
|---|---|---|---|
| 1 | [Name] | [Purpose] | [Which lessons suggest this] |
```

**Phase D: Execute Improvements**

For each approved improvement:

1. Read the current skill file
2. Apply the change
3. Log in `changelog.md`
4. Mark lesson/bug as "Applied"
5. Update `memory.md` with the new pattern

**Phase E: Generate Quarterly Report**

Write to `~/.claude/skills/_evolution/quarterly/[YYYY-QX]-review.md`:

```markdown
# Quarterly Skill Evolution Review — [Quarter Year]

## Summary
- **Bugs logged:** [X] (Fixed: [X], Open: [X])
- **Lessons captured:** [X] (Applied: [X], Pending: [X])
- **Retrospectives completed:** [X]
- **Skills improved:** [X]
- **New skills created:** [X]

## Key Improvements Made
1. [Improvement 1 — which skill, what changed, why]
2. [Improvement 2]
3. [Improvement 3]

## Impact
| Metric | Before | After |
|---|---|---|
| Avg engagement time | [X] hours | [X] hours |
| Bug rate per engagement | [X] | [X] |
| Client satisfaction signals | [Description] | [Description] |

## Top Patterns Learned
1. **[Pattern]** — Now codified in [skill]
2. **[Pattern]** — Now codified in [skill]

## Next Quarter Focus
1. [Priority area 1]
2. [Priority area 2]
3. [Priority area 3]

## Full Changelog
[Link to changelog.md entries for this quarter]
```

### 5. View Memory — `/skill-evolution --memory`

Display the current state of institutional knowledge:

```markdown
# Agency Knowledge Base — [Date]

## Quick Stats
- Total lessons: [X]
- Total bugs fixed: [X]
- Proven patterns: [X]
- Anti-patterns: [X]
- Last quarterly review: [Date]
- Next quarterly review: [Date]

## Top Proven Patterns
1. [Pattern — from what-works.md]
2. [Pattern]
3. [Pattern]

## Active Anti-Patterns (Avoid These)
1. [Anti-pattern — why it fails]
2. [Anti-pattern]

## Recent Lessons (Last 30 Days)
| Date | Lesson | Applied? |
|---|---|---|
| [Date] | [Summary] | [Yes/No] |

## Open Items
- [X] bugs pending fix
- [X] lessons pending application
- [X] improvements planned for next quarter
```

### 6. Search Memory — `/skill-evolution --search [keyword]`

Search across all knowledge base files for specific topics:

```bash
# Search for all mentions of "Thai font" across the knowledge base
grep -r "Thai font" ~/.claude/skills/_evolution/
```

Returns matching entries with context from bugs, lessons, patterns, and retrospectives.

---

## memory.md — Master Index

The central file that stays concise and links to details:

```markdown
# Skill Evolution — Master Memory

**Last updated:** [Date]
**Knowledge entries:** [X]

## Critical Rules (Always Follow)
- Thai fonts: Sathu (body) + Krungthep (bold) — never Thonburi/Ayuthaya
- Thai font sizes: +3-4pt larger than English equivalents
- PDF page size: A4 for Thai market clients
- Never fabricate client data — incomplete is better than wrong
- Run onboarding BEFORE audit — always

## Proven Workflow Order
1. `/client-manager --pipeline` → track prospect
2. `/geo-onboarding` or `/market-onboarding` → intake
3. `/geo-audit` or `/market-audit` → diagnosis
4. `/implementation-orchestrator` → plan
5. Execute skills per sprint plan
6. `/geo-report-pdf` or `/market-report-pdf` → deliver
7. `/geo-monitor` or `/market-report` → track monthly
8. `/skill-evolution --retro` → learn

## Known Issues (Active)
- [Link to bugs/bug-log.md for open items]

## Pattern Library
- [Link to patterns/what-works.md]
- [Link to patterns/anti-patterns.md]
- [Link to patterns/client-preferences.md]

## Recent Changes
- [Date]: [Brief description of last change]
- [Date]: [Brief description]

## Quarterly Review Schedule
- Q1 (Jan): [Date — status]
- Q2 (Apr): [Date — status]
- Q3 (Jul): [Date — status]
- Q4 (Oct): [Date — status]
```

---

## Automatic Learning Triggers

The skill-evolution system should be invoked at these natural points:

| Trigger | Command | Who Initiates |
|---|---|---|
| Bug encountered during work | `/skill-evolution --bug` | Immediate — you or user |
| Useful insight noticed | `/skill-evolution --lesson` | During work — quick note |
| Sprint completed | `/skill-evolution --retro [slug]` | After sprint milestone |
| Client offboarded | `/skill-evolution --retro [slug]` | End of engagement |
| Every 3 months | `/skill-evolution --quarterly` | Scheduled review |
| Before starting new skill dev | `/skill-evolution --memory` | Check existing knowledge |
| Investigating a problem | `/skill-evolution --search [topic]` | Research existing knowledge |

---

## Changelog Format

Every change to a skill file made through this system is logged:

```markdown
# Skill Evolution Changelog

## [Date]
- **Skill:** [skill-name]
- **File:** [file path]
- **Change:** [What was changed]
- **Reason:** Bug #[X] / Lesson #[X] / Quarterly Review [Q]
- **Impact:** [What this improves]

---
```

---

## Integration with Existing Memory

This system complements (not replaces) the existing auto-memory at:
`~/.claude/projects/-Users-ballbadboy-Downloads/memory/MEMORY.md`

**Division of responsibility:**
- `MEMORY.md` → Session-level memory, user preferences, project context
- `_evolution/memory.md` → Skill-level knowledge, patterns, bugs, improvements

Cross-reference between them when relevant.

---

## Quick Reference

```
/skill-evolution --bug                    ← Log a bug (immediate fix)
/skill-evolution --lesson                 ← Log a lesson learned
/skill-evolution --retro [client-slug]    ← Post-engagement retrospective
/skill-evolution --quarterly              ← Quarterly system review + code improvement
/skill-evolution --memory                 ← View current knowledge base
/skill-evolution --search [keyword]       ← Search knowledge base
```
