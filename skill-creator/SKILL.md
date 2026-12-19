---
name: skill-creator
description: >
  Skill Creator — สร้าง Claude Code skill ใหม่แบบ interactive
  ถามข้อมูลทีละขั้น สร้าง SKILL.md พร้อม frontmatter, logic, commands
  รองรับทั้ง simple skill และ orchestrator skill ที่มี subagents
  ใช้เมื่อผู้ใช้พิมพ์: /skill-creator, สร้าง skill, create skill, new skill,
  skill ใหม่, เพิ่ม skill
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Agent
---

# Skill Creator — Claude Code Skill Generator

> สร้าง skill ใหม่สำหรับ Claude Code แบบ interactive
> ถามทีละ 2-3 คำถาม → สร้าง SKILL.md ที่พร้อมใช้งาน

---

## Paths

- **Skills directory**: `~/.claude/skills/`
- **Backup (Finder-visible)**: `~/Downloads/Claude-Skills/`
- **Agents directory**: `~/.claude/agents/`
- **Skill Evolution**: `~/.claude/skills/_evolution/`

---

## Workflow

### Phase 1: Gather Requirements (Interactive)

ถามผู้ใช้ทีละ block (2-3 คำถาม/รอบ):

**Block 1 — ข้อมูลพื้นฐาน:**
1. ชื่อ skill (slug format, เช่น `market-seo`, `geo-schema`)
2. อธิบายสั้นๆ ว่า skill นี้ทำอะไร (1-2 ประโยค)
3. ภาษาหลักของ skill (ไทย/อังกฤษ/ทั้งสองภาษา)

**Block 2 — ความสามารถ:**
1. คำสั่ง/commands ที่ต้องการ (เช่น `/skill-name action`)
2. ต้องใช้ tools อะไรบ้าง? (เลือกจาก: Read, Write, Edit, Bash, Glob, Grep, WebFetch, WebSearch, Agent)
3. ต้องมี subagents ไหม? (ถ้ามี → Orchestrator pattern)

**Block 3 — Logic & Behavior:**
1. ขั้นตอนการทำงานหลัก (step-by-step)
2. ต้องสร้างไฟล์ output อะไรบ้าง?
3. มี trigger words อะไรที่ควรเรียกใช้ skill นี้?

**Block 4 — Advanced (ถ้าจำเป็น):**
1. ต้องเชื่อมต่อกับ skill อื่นไหม?
2. ต้องใช้ external scripts/fonts/data?
3. มี hooks ไหม? (PreToolUse, PostToolUse, Stop)

### Phase 2: Generate Skill

เมื่อได้ข้อมูลครบ สร้างไฟล์ตามโครงสร้าง:

```
~/.claude/skills/{skill-name}/
├── SKILL.md          # Main skill file (required)
├── scripts/          # Helper scripts (if needed)
├── templates/        # Output templates (if needed)
└── data/             # Reference data (if needed)
```

#### SKILL.md Template Structure

```markdown
---
name: {skill-name}
description: >
  {description — 2-5 lines}
  ใช้เมื่อผู้ใช้พิมพ์: {trigger words comma separated}
allowed-tools: {tools comma separated}
---

# {Skill Title}

> {One-line philosophy or purpose}

---

## Quick Reference

| Command | What It Does |
|---------|-------------|
| `/{skill-name} {action}` | {description} |

---

## Workflow / Logic

### Step 1: {name}
{detailed instructions}

### Step 2: {name}
{detailed instructions}

---

## Output Format

{describe expected output format}

---

## Error Handling

| Scenario | Action |
|----------|--------|
| {error case} | {what to do} |

---

## Integration

- Related skills: {list}
- Data dependencies: {list}
```

### Phase 3: Register & Verify

1. **สร้างโฟลเดอร์** `~/.claude/skills/{skill-name}/`
2. **เขียน SKILL.md** ด้วยข้อมูลที่ได้
3. **ฝัง Auto-Evolution Protocol** — **บังคับ** ต้อง append section นี้ท้าย SKILL.md ทุกครั้ง:
   ```markdown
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
   ```
4. **ทดสอบ** — อ่าน SKILL.md กลับมาตรวจว่ามี Auto-Evolution Protocol section
5. **แจ้งผู้ใช้** — บอกว่าต้อง restart Claude Code session เพื่อให้ skill ใหม่ปรากฏใน `/` commands

### Phase 4: Post-Creation

1. **Log to changelog**: เพิ่มรายการใน `~/.claude/skills/_evolution/changelog.md`
2. **Update README**: เพิ่ม skill ใหม่ใน `~/.claude/skills/README.md` table
3. **Update OPERATIONS-MANUAL**: ถ้า skill เกี่ยวข้องกับ workflow หลัก

---

## Skill Types & Patterns

### Type 1: Simple Skill
- ไฟล์เดียว SKILL.md
- ทำงานตรงๆ ไม่มี subagents
- ตัวอย่าง: `geo-citability`, `market-copy`

### Type 2: Orchestrator Skill
- SKILL.md + Agent files ใน `~/.claude/agents/`
- แตกงานให้ subagents ทำพร้อมกัน (parallel)
- ตัวอย่าง: `geo-audit`, `market-audit`
- **ต้องสร้าง agent files** ใน `~/.claude/agents/{agent-name}.md`

### Type 3: Interactive Skill
- ถามผู้ใช้เป็นขั้นตอน (เหมือน wizard)
- เก็บข้อมูลแล้วสร้าง output
- ตัวอย่าง: `geo-onboarding`, `market-onboarding`

### Type 4: Generator Skill
- สร้างไฟล์ output (PDF, markdown, code)
- อาจใช้ scripts ช่วย
- ตัวอย่าง: `geo-report-pdf`, `market-report-pdf`

---

## Best Practices (เขียนลงใน skill ที่สร้าง)

1. **Description ต้องละเอียด** — Claude ใช้ description ตัดสินใจว่าจะเรียก skill หรือไม่
2. **Trigger words ต้องครอบคลุม** — ใส่ทั้งไทยและอังกฤษ
3. **allowed-tools ใส่เฉพาะที่ใช้** — ไม่ใส่ tool ที่ไม่จำเป็น
4. **Error handling ต้องมี** — skill ต้องรู้ว่าจะทำอะไรเมื่อเกิดปัญหา
5. **Output format ต้องชัด** — บอก Claude ว่าจะ output ออกมาเป็นอะไร
6. **กฎ 3 คำถาม** — ถามผู้ใช้ทีละ 2-3 คำถาม ไม่ถล่มรวด

---

## Example: Creating a Simple Skill

**User says:** "สร้าง skill สำหรับวิเคราะห์ competitor pricing"

**Skill Creator will:**
1. ถาม Block 1 → ชื่อ: `competitor-pricing`, ทำอะไร: วิเคราะห์ราคาคู่แข่ง
2. ถาม Block 2 → commands: `/competitor-pricing analyze <url>`, tools: WebFetch, Read, Write
3. ถาม Block 3 → steps: fetch pricing page → extract prices → compare → report
4. สร้าง `~/.claude/skills/competitor-pricing/SKILL.md`
5. Copy ไป `~/.claude/skills-repo/competitor-pricing/`
6. Log ใน changelog
7. แจ้ง: "สร้างเสร็จแล้ว! Restart session เพื่อใช้ `/competitor-pricing`"

---

## Validation Checklist

ก่อนบันทึก skill ต้องตรวจ:

- [ ] YAML frontmatter ถูกต้อง (name, description, allowed-tools)
- [ ] Description มี trigger words
- [ ] มี Quick Reference table
- [ ] มี Workflow/Logic section
- [ ] มี Output Format section
- [ ] มี Error Handling section
- [ ] ไม่มี typo ใน tool names
- [ ] **มี Auto-Evolution Protocol section ท้ายไฟล์** ← ห้ามลืม!
- [ ] Changelog อัปเดตแล้ว
- [ ] Backup sync ไป `~/Downloads/Claude-Skills/` แล้ว

---

## Commands

| Command | What It Does |
|---------|-------------|
| `/skill-creator` | เริ่มสร้าง skill ใหม่แบบ interactive |
| `/skill-creator from <description>` | สร้าง skill จาก description ที่ให้มา |
| `/skill-creator clone <existing-skill>` | Clone skill ที่มีอยู่แล้วแก้เป็นตัวใหม่ |
| `/skill-creator list` | แสดง skill ทั้งหมดที่มี |
| `/skill-creator template <type>` | แสดง template ตาม type (simple/orchestrator/interactive/generator) |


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
