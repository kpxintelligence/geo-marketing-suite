---
name: client-manager
description: Agency CRM and client portfolio management. View all clients, track engagement status, monitor deliverable progress, flag at-risk accounts, manage invoicing milestones, and generate pipeline reports. The command center for running a multi-client agency.
allowed-tools:
  - Read
  - Glob
  - Bash
  - Write
  - Edit
---

# Client Manager

## Purpose

Manage the entire client portfolio from a single command. Track engagement status, monitor deliverables, flag accounts needing attention, and maintain a clear picture of the agency's pipeline and revenue.

**Problem it solves:** With 5+ clients running simultaneously, it's easy to lose track of who needs what, which deliverables are overdue, and which clients are at risk of churning. This skill is the agency's command center.

---

## Commands

### 1. Dashboard — `/client-manager` or `/client-manager --dashboard`

Scans all client folders and produces a portfolio overview:

```markdown
# Agency Dashboard — [Date]

## Active Clients: [X] | Pipeline: [X] | Churned: [X]

| # | Client | Services | Status | Health | Next Action | Due |
|---|---|---|---|---|---|---|
| 1 | [Name] | GEO+MKT | Active | 🟢 | Monthly report | Mar 15 |
| 2 | [Name] | GEO | Active | 🟡 | Schema pending approval | Mar 10 |
| 3 | [Name] | MKT | Active | 🔴 | No contact 3 weeks | OVERDUE |
| 4 | [Name] | GEO+MKT | Pipeline | 🟢 | Send proposal | Mar 12 |

## Revenue Summary
- **Monthly Recurring:** ฿[X]/month ([X] clients)
- **Pipeline Value:** ฿[X] ([X] prospects)
- **At Risk:** ฿[X] ([X] clients flagged)

## Alerts
- 🔴 [Client X]: No deliverable in 21+ days
- 🟡 [Client Y]: Implementation plan 60% stalled
- 🟡 [Client Z]: Proposal expires in 3 days
```

**How it works:**
1. Scan `clients/*/profile.md` for all client profiles
2. Read each profile's status field
3. Check `implementation-plan.md` for progress percentage
4. Check file modification dates for activity recency
5. Read `engagement.md` for contract/revenue details
6. Flag health issues based on rules (see Health Scoring)

### 2. Client Detail — `/client-manager --client [slug]`

Deep dive into a single client:

```markdown
# Client Detail: [Business Name]

## Quick Stats
| Field | Value |
|---|---|
| Slug | [client-slug] |
| Since | [Onboarding date] |
| Services | [GEO / MKT / Both] |
| Maturity | [Level X] |
| Monthly Fee | ฿[X] |
| Status | [Active / Pipeline / Paused / Churned] |
| Health | [🟢/🟡/🔴] |

## Score History
| Date | GEO Score | MKT Baseline | Citability | Notes |
|---|---|---|---|---|
| [Date] | [X]/100 | [X]/12 | [X]/100 | Onboarding |
| [Date] | [X]/100 | [X]/12 | [X]/100 | Post-Sprint 1 |

## Implementation Progress
- Sprint 0: ✅ Complete (5/5)
- Sprint 1: 🔄 In Progress (3/7)
- Sprint 2: ⬜ Not Started
- Overall: 38% complete

## Deliverables Log
| Date | Deliverable | Type | Status |
|---|---|---|---|
| [Date] | GEO Audit Report | PDF | ✅ Delivered |
| [Date] | Schema Markup | JSON-LD | ✅ Implemented |
| [Date] | FAQ Content (EN+TH) | Content | 🔄 In Review |
| [Date] | Monthly Report | PDF | ⬜ Due Mar 15 |

## Communication Log
| Date | Type | Summary |
|---|---|---|
| [Date] | Email | Sent audit report |
| [Date] | Call | Reviewed Sprint 0 results |
| [Date] | Email | Client approved schema |

## Files
- `clients/[slug]/profile.md`
- `clients/[slug]/baseline-audit.md`
- `clients/[slug]/implementation-plan.md`
- `clients/[slug]/engagement.md`
- [List all files in client folder]
```

### 3. New Engagement — `/client-manager --new-engagement [slug]`

Create or update the engagement/contract tracking file for a client:

```markdown
# Engagement: [Business Name]

## Contract Details
| Field | Value |
|---|---|
| Start Date | [Date] |
| Contract Type | [Retainer / Project / Performance] |
| Duration | [X months / Ongoing] |
| Monthly Fee | ฿[X] |
| Setup Fee | ฿[X] |
| Ad Spend (managed) | ฿[X]/month |
| Payment Terms | [Net 15 / Net 30] |
| Auto-Renewal | [Yes / No] |
| Notice Period | [30 days] |

## Services Included
- [ ] GEO Optimization
- [ ] Schema Markup
- [ ] AI Citation Monitoring
- [ ] Content Creation (EN)
- [ ] Content Creation (TH)
- [ ] Marketing Audit
- [ ] Paid Ads Management
- [ ] Social Media Management
- [ ] Email Marketing
- [ ] Monthly Reporting
- [ ] Quarterly Strategy Review

## Billing Schedule
| Month | Amount | Status | Invoice # | Paid Date |
|---|---|---|---|---|
| Month 1 | ฿[X] + ฿[setup] | [Paid/Pending/Overdue] | [#] | [Date] |
| Month 2 | ฿[X] | [Paid/Pending/Overdue] | [#] | [Date] |
| Month 3 | ฿[X] | [Paid/Pending/Overdue] | [#] | [Date] |

## Deliverable Schedule
| Deliverable | Frequency | Next Due |
|---|---|---|
| GEO Audit | Quarterly | [Date] |
| Monthly Report | Monthly | [Date] |
| Content Batch | Monthly | [Date] |
| Strategy Review | Quarterly | [Date] |
| Citation Report | Monthly | [Date] |

## Renewal Notes
- Contract renewal date: [Date]
- Upsell opportunities: [Notes]
- Risk factors: [Notes]
```

Write to `clients/[slug]/engagement.md`.

### 4. Add Communication Log — `/client-manager --log [slug]`

Prompt user for:
- Date (default: today)
- Type (Email / Call / Meeting / Chat / Deliverable)
- Summary (1-2 sentences)

Append to `clients/[slug]/comms-log.md`:

```markdown
| [Date] | [Type] | [Summary] |
```

### 5. Pipeline Report — `/client-manager --pipeline`

Show prospects and their conversion status:

```markdown
# Sales Pipeline — [Date]

## Pipeline Stages

| Stage | Count | Value |
|---|---|---|
| Lead (New inquiry) | [X] | ฿[X] |
| Discovery (Call scheduled/done) | [X] | ฿[X] |
| Proposal (Sent, awaiting response) | [X] | ฿[X] |
| Negotiation (Revising terms) | [X] | ฿[X] |
| Closed Won | [X] | ฿[X] |
| Closed Lost | [X] | ฿[X] |
| **Total Pipeline** | **[X]** | **฿[X]** |

## Active Prospects

| Client | Stage | Value | Next Action | Days in Stage | Probability |
|---|---|---|---|---|---|
| [Name] | Proposal | ฿[X]/mo | Follow up call | 5 days | 60% |
| [Name] | Discovery | ฿[X]/mo | Send audit | 2 days | 30% |

## Weighted Pipeline Value: ฿[X]/month

## Conversion Metrics
- Lead → Discovery: [X]%
- Discovery → Proposal: [X]%
- Proposal → Close: [X]%
- Average Sales Cycle: [X] days
```

### 6. At-Risk Alert — `/client-manager --alerts`

Scan all clients and flag issues:

```markdown
# Client Alerts — [Date]

## 🔴 Critical (Action Required Today)

### [Client Name]
- **Issue:** No deliverable sent in 28 days
- **Last contact:** [Date]
- **Action:** Schedule check-in call, prepare progress update
- **Revenue at risk:** ฿[X]/month

---

## 🟡 Warning (Action Required This Week)

### [Client Name]
- **Issue:** Implementation plan stalled at 40% for 2 weeks
- **Blocked by:** Client hasn't provided GA4 access
- **Action:** Send reminder email, offer alternative approach

### [Client Name]
- **Issue:** Proposal expires in 5 days
- **Sent:** [Date]
- **Action:** Follow-up call per proposal sequence (Day 7)

---

## 🟢 Healthy (No Action Needed)

| Client | Last Deliverable | Next Due | Progress |
|---|---|---|---|
| [Name] | 3 days ago | Mar 15 | 72% |
| [Name] | 1 day ago | Mar 20 | 45% |
```

---

## Health Scoring Rules

Client health is auto-calculated based on:

| Signal | 🟢 Healthy | 🟡 Warning | 🔴 Critical |
|---|---|---|---|
| Days since last deliverable | <14 days | 14-28 days | >28 days |
| Days since last communication | <10 days | 10-21 days | >21 days |
| Implementation progress | On track | 1+ week behind | 2+ weeks behind |
| Invoice status | Paid on time | Pending >7 days | Overdue >30 days |
| Score trend | Improving | Flat | Declining |

**Overall health = worst signal.** One critical signal makes the client 🔴 regardless of other signals.

---

## Client Lifecycle Stages

```
Lead → Discovery → Proposal → Negotiation → Onboarding → Active → Renewal
                                                              ↓
                                                          Paused / Churned
```

| Stage | Definition | Files Expected |
|---|---|---|
| **Lead** | Initial inquiry, no call yet | None (tracked in pipeline only) |
| **Discovery** | Discovery call done, gathering data | None or partial profile |
| **Proposal** | Proposal sent, awaiting response | `CLIENT-PROPOSAL.md` |
| **Negotiation** | Revising scope/pricing | Updated proposal |
| **Onboarding** | Contract signed, intake in progress | `profile.md` being created |
| **Active** | Fully engaged, deliverables flowing | Full folder structure |
| **Renewal** | Contract expiring within 30 days | Renewal proposal needed |
| **Paused** | Client requested pause | Note reason in `engagement.md` |
| **Churned** | Client left | Post-mortem in `engagement.md` |

---

## Status Field in profile.md

The client-manager reads and updates the `**Status:**` field in each client's `profile.md`:

```markdown
**Status:** Active          ← Normal operation
**Status:** Pipeline        ← Prospect, not yet signed
**Status:** Paused          ← Temporarily on hold
**Status:** Churned         ← No longer a client
**Status:** Renewal         ← Contract expiring soon
```

---

## Automated Checks (What Gets Scanned)

When building the dashboard, the skill scans:

1. **`clients/*/profile.md`** — Client name, status, services, domain
2. **`clients/*/engagement.md`** — Revenue, contract dates, billing status
3. **`clients/*/implementation-plan.md`** — Progress %, sprint status
4. **`clients/*/comms-log.md`** — Last communication date
5. **File modification dates** — Last time any file in client folder was updated
6. **`clients/*/baseline-audit.md`** or **`marketing-baseline.md`** — Scores
7. **`GEO-REPORT-*.pdf`** or **`MARKET-REPORT-*.pdf`** — Last report date

---

## Monthly Agency Report — `/client-manager --agency-report`

Generate a high-level agency performance summary:

```markdown
# Agency Monthly Report — [Month Year]

## Portfolio Summary
- Active Clients: [X]
- New Clients This Month: [X]
- Churned This Month: [X]
- Net Growth: [+/-X]

## Revenue
- Monthly Recurring Revenue: ฿[X]
- MRR Growth: [+/-X]% vs last month
- Pipeline Weighted Value: ฿[X]
- Overdue Invoices: ฿[X] ([X] clients)

## Delivery Performance
- Total Tasks Completed: [X]
- Avg Implementation Progress: [X]%
- Reports Delivered On Time: [X]/[X] ([X]%)
- Avg Client Health Score: [🟢/🟡/🔴]

## Client Score Improvements
| Client | GEO Before | GEO After | MKT Before | MKT After |
|---|---|---|---|---|
| [Name] | [X] | [X] (+[X]) | [X] | [X] (+[X]) |

## Top Wins
1. [Client X]: GEO Score +15 points after schema implementation
2. [Client Y]: First AI citation detected on Perplexity
3. [Client Z]: Conversion rate improved 40% after landing page rewrite

## Challenges
1. [Challenge 1]
2. [Challenge 2]

## Next Month Priorities
1. [Priority 1]
2. [Priority 2]
3. [Priority 3]
```

---

## File Structure

All client-manager data lives within the existing `clients/` folder:

```
clients/
├── [client-slug-1]/
│   ├── profile.md              ← From onboarding
│   ├── engagement.md           ← From client-manager
│   ├── comms-log.md            ← From client-manager
│   ├── implementation-plan.md  ← From implementation-orchestrator
│   ├── baseline-audit.md       ← From geo-onboarding
│   ├── marketing-baseline.md   ← From market-onboarding
│   └── ...
├── [client-slug-2]/
│   └── ...
└── pipeline.md                 ← Prospect tracking (from client-manager)
```

---

## Integration with Other Skills

| Trigger | What client-manager does |
|---|---|
| After `/geo-onboarding` | New client appears in dashboard |
| After `/market-onboarding` | New client appears in dashboard |
| After `/implementation-orchestrator` | Progress % updates |
| After `/geo-report-pdf` or `/market-report-pdf` | Deliverable logged |
| After `/market-proposal` | Pipeline prospect updated |
| Monthly | Run `--agency-report` for portfolio review |

---

## Quick Reference

```
/client-manager                          ← Dashboard (all clients)
/client-manager --client [slug]          ← Single client detail
/client-manager --new-engagement [slug]  ← Create/update contract
/client-manager --log [slug]             ← Add communication entry
/client-manager --pipeline               ← Sales pipeline view
/client-manager --alerts                 ← At-risk client alerts
/client-manager --agency-report          ← Monthly agency performance
```
