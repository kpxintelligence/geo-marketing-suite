# วิธีใช้ Marketing Skills ใน OpenCode

## ภาพรวม
ติดตั้ง 61 skills ไว้ใน `~/.claude/skills/` แล้ว ซึ่งทำงานกับ **Claude Code**
OpenCode ใช้ระบบต่างกัน แต่สามารถ **เข้าถึงและใช้** skills เหล่านี้ได้

## ความแตกต่างระหว่าง OpenCode กับ Claude Code

| คุณสมบัติ | Claude Code | OpenCode |
|----------|-------------|----------|
| ที่เก็บ Skills | `~/.claude/skills/` | `~/.config/opencode/agents/` |
| รูปแบบไฟล์ | SKILL.md + YAML | .md agents และ commands |
| วิธีเรียกใช้ | `/ชื่อ-skill` หรือพิมพ์ธรรมดา | อ่านไฟล์ skill โดยตรง |

## วิธีใช้งาน (3 วิธี)

### วิธีที่ 1: บอกให้อ่านไฟล์ (ง่ายที่สุด)
บอก OpenCode ให้อ่าน skill file ตรงๆ:

```
"อ่าน ~/.claude/skills/seo-audit-detailed/SKILL.md แล้ว audit https://example.com ให้หน่อย"
```

OpenCode จะ:
1. อ่านคำสั่งใน skill
2. ทำตามขั้นตอน
3. ให้ผลลัพธ์

### วิธีที่ 2: ใช้ OpenCode Agents ที่สร้างไว้
มี 3 agents อยู่ใน `~/.config/opencode/agents/marketing/`:

- **seo-audit-agent** — ตรวจ SEO เชิงลึก
- **geo-marketing-agent** — ตรวจ SEO+GEO แบบ hybrid
- **content-strategy-agent** — วางแผน content

ใช้งาน:
```
"ใช้ seo-audit-agent ตรวจ https://example.com"
"ใช้ geo-marketing-agent audit เว็บนี้"
```

### วิธีที่ 3: สร้าง Custom Commands
สร้าง command ที่ห่อ skill ไว้:

ตัวอย่าง: `~/.config/opencode/command/gsd-marketing-audit.md`

```markdown
# Marketing Audit Command

## คำอธิบาย
รัน marketing audit โดยใช้ skills ที่ติดตั้งไว้

## การใช้งาน
/gsd-marketing-audit <url-เว็บ>

## ขั้นตอน
1. โหลด ~/.claude/skills/seo-geo-hybrid/SKILL.md
2. รัน audit ตาม URL ที่ให้มา
3. สร้างรายงาน
```

## ตัวอย่างคำสั่งที่ใช้บ่อย

### ตรวจ SEO
```
"อ่าน skill seo-audit-detailed แล้วตรวจเว็บ https://site.com"
```

### ตรวจ GEO
```
"รัน GEO audit ให้ https://site.com"
```

### ตรวจแบบ Hybrid
```
"อ่าน skill seo-geo-hybrid แล้ว audit เว็บนี้"
```

### วางแผน Content
```
"อ่าน skill content-strategy แล้วช่วยวางแผน content 3 เดือน"
```

### เขียน Copy
```
"อ่าน skill copywriting แล้วเขียน copy ให้ landing page"
```

## ข้อสำคัญ

1. **Skills ใช้ได้ทันที** — OpenCode อ่านและทำตามได้
2. **ไม่ต้องติดตั้งแยก** — อยู่ใน ~/.claude/skills/ แล้ว
3. **เอกสารใช้ได้ทั้งสองระบบ** — TEAM-HANDBOOK-TH.md ใช้ได้ทั้ง Claude Code และ OpenCode

## อ่านเอกสาร

```bash
# ใน OpenCode พิมพ์:
"อ่าน ~/.claude/skills/TEAM-HANDBOOK-TH.md"
"อ่าน ~/.claude/skills/CHEAT-SHEET-TH.md"
```

## สรุป

- Skills ติดตั้งไว้ใน `~/.claude/skills/` แล้ว
- OpenCode ใช้ได้โดยบอกให้อ่านไฟล์
- ไม่ต้องติดตั้งเพิ่ม แค่อ้างอิงไฟล์ได้เลย
- สร้าง OpenCode agents ไว้ 3 ตัวสำหรับเรียกใช้ง่ายๆ
