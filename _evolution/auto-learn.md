# Auto-Evolution Protocol

**Version:** 1.0  
**Created:** 2026-04-09

This file defines how each skill participates in the agency-wide self-learning system.

---

## BEFORE Starting Any Engagement

1. **Read `memory.md`** → Apply all Critical Rules listed there
2. **Read `patterns/what-works.md`** → Use proven patterns
3. **Read `patterns/anti-patterns.md`** → Avoid known failures
4. **Read `bugs/bug-log.md`** → Check for active bugs that may affect this engagement

---

## AFTER Completing Any Engagement

1. **Update `engagement-counter.md`** → Increment counter, log engagement type and date
2. **If new bug found** → Append to `bugs/bug-log.md` with:
   - Bug ID (BUG-XXX, next in sequence)
   - Symptom, root cause, fix applied
3. **If new lesson learned** → Append to `lessons/lessons-index.md`
4. **If new pattern discovered** → Append to `patterns/what-works.md` or `patterns/anti-patterns.md`
5. **If counter hits 10-interval** → Auto-generate mini-retrospective and append to `changelog.md`
6. **If counter hits 30-interval** → Propose self-improvement to user (skill rewrite, new capability)

---

## Bug Log Format

```markdown
| BUG-XXX | [Date] | [Skill] | [Symptom] | [Root Cause] | [Fix] | [Status: Active/Fixed] |
```

## Lesson Format

```markdown
| [Date] | [Category] | [Skill] | [Lesson] | [Action Taken] | [Status: Applied/Pending] |
```

## Pattern Format

```markdown
### [Pattern Name]
**Context:** When does this apply?
**Pattern:** What to do
**Why it works:** Evidence or reasoning
**Example:** Real case where this was used
```

---

## Quarterly Review Schedule

Run `/skill-evolution --retro` at the start of each quarter:
- Q1 (April): ✅ Completed 2026-04-09
- Q2 (July): Scheduled
- Q3 (October): Scheduled
- Q4 (January 2027): Scheduled
