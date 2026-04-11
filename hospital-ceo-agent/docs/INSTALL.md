# Installation & Uninstallation Guide
# คู่มือการติดตั้งและถอนการติดตั้ง

---

## สารบัญ / Table of Contents

1. [ข้อกำหนดเบื้องต้น / Prerequisites](#prerequisites)
2. [วิธีติดตั้ง / Installation](#installation)
3. [ตรวจสอบการติดตั้ง / Verify Installation](#verify)
4. [การอัพเดท / Update](#update)
5. [การถอนการติดตั้ง / Uninstallation](#uninstallation)
6. [การแก้ไขปัญหา / Troubleshooting](#troubleshooting)

---

## <a name="prerequisites"></a>1. ข้อกำหนดเบื้องต้น / Prerequisites

### สิ่งที่ต้องมี:

| รายการ | เวอร์ชันขั้นต่ำ | ตรวจสอบด้วยคำสั่ง |
|--------|--------------|------------------|
| **Claude Code CLI** | Latest | `claude --version` |
| **Git** | 2.30+ | `git --version` |
| **GitHub CLI** (optional) | 2.0+ | `gh --version` |
| **Node.js** (optional, สำหรับ scripts) | 18+ | `node --version` |

### ตรวจสอบ Claude Code:
```bash
# ตรวจสอบว่า Claude Code ติดตั้งแล้ว
claude --version

# ถ้ายังไม่มี ติดตั้งด้วย:
npm install -g @anthropic-ai/claude-code
```

### ตรวจสอบว่า skills directory อยู่ที่ไหน:
```bash
# Claude Code skills มักอยู่ที่:
# macOS/Linux: ~/.claude/skills/
# หรือใน project directory: .claude/skills/

# ตรวจสอบ Claude Code config
claude config list
```

---

## <a name="installation"></a>2. วิธีติดตั้ง / Installation

### วิธีที่ 1: Clone จาก GitHub (แนะนำ)

```bash
# === ขั้นตอนที่ 1: Clone repository ===
git clone https://github.com/ballbadboy/hospital-ceo-agent.git

# === ขั้นตอนที่ 2: เข้าไปในโฟลเดอร์ ===
cd hospital-ceo-agent

# === ขั้นตอนที่ 3: ตรวจสอบไฟล์ครบ ===
ls -la
# ต้องเห็น: SKILL.md, agents/, jci/, references/, templates/, workflows/, knowledge/

# === ขั้นตอนที่ 4: Copy ไปยัง Claude Code skills directory ===

# สำหรับใช้แบบ Global (ทุก project):
cp -r . ~/.claude/skills/hospital-ceo-agent/

# หรือสำหรับใช้เฉพาะ project:
cp -r . /path/to/your/project/.claude/skills/hospital-ceo-agent/
```

### วิธีที่ 2: ดาวน์โหลด ZIP

```bash
# === ดาวน์โหลดจาก GitHub ===
# ไปที่: https://github.com/ballbadboy/hospital-ceo-agent
# กด "Code" > "Download ZIP"

# === แตกไฟล์ ===
unzip hospital-ceo-agent-main.zip
mv hospital-ceo-agent-main hospital-ceo-agent

# === Copy ไปยัง skills directory ===
cp -r hospital-ceo-agent ~/.claude/skills/
```

### วิธีที่ 3: ใช้ GitHub CLI

```bash
# === Clone ด้วย gh ===
gh repo clone ballbadboy/hospital-ceo-agent

# === Copy ไปยัง skills directory ===
cp -r hospital-ceo-agent ~/.claude/skills/
```

### วิธีที่ 4: ใช้เป็น Submodule (สำหรับ project ที่มี git)

```bash
# === เพิ่มเป็น git submodule ===
cd /path/to/your/project
git submodule add https://github.com/ballbadboy/hospital-ceo-agent.git .claude/skills/hospital-ceo-agent

# === ข้อดี: อัพเดทได้ง่ายด้วย ===
git submodule update --remote
```

---

## <a name="verify"></a>3. ตรวจสอบการติดตั้ง / Verify Installation

### 3.1 ตรวจสอบโครงสร้างไฟล์:

```bash
# ตรวจสอบว่าไฟล์ครบ (ต้องเห็น 36+ ไฟล์)
find ~/.claude/skills/hospital-ceo-agent -name "*.md" | wc -l

# ตรวจสอบโครงสร้าง
tree ~/.claude/skills/hospital-ceo-agent --dirsfirst
# หรือถ้าไม่มี tree:
ls -R ~/.claude/skills/hospital-ceo-agent
```

### 3.2 ตรวจสอบไฟล์สำคัญ:

```bash
# ต้องมีไฟล์เหล่านี้:
ls ~/.claude/skills/hospital-ceo-agent/SKILL.md          # Main orchestrator
ls ~/.claude/skills/hospital-ceo-agent/agents/            # 10 agent files
ls ~/.claude/skills/hospital-ceo-agent/jci/               # 17 JCI files
ls ~/.claude/skills/hospital-ceo-agent/knowledge/          # Knowledge system
ls ~/.claude/skills/hospital-ceo-agent/docs/               # Documentation
```

### 3.3 ทดสอบการทำงาน:

```bash
# เปิด Claude Code แล้วทดสอบ:
claude

# พิมพ์คำสั่งทดสอบ:
# "ช่วยวิเคราะห์ต้นทุนต่อเตียงของ รพ.เอกชน 200 เตียง"
# ถ้า skill ทำงาน — จะเห็น CEO Agent เริ่มถามข้อมูล
```

### 3.4 Checklist การติดตั้ง:

- [ ] SKILL.md อยู่ใน skills directory
- [ ] agents/ มีครบ 10 ไฟล์
- [ ] jci/ มีครบ 17 ไฟล์
- [ ] references/ มี 6 ไฟล์
- [ ] templates/ มี 2 ไฟล์
- [ ] workflows/ มี 3 ไฟล์
- [ ] knowledge/ directory มีอยู่ (อาจว่างตอนแรก)
- [ ] ทดสอบ trigger ได้สำเร็จ

---

## <a name="update"></a>4. การอัพเดท / Update

### อัพเดทจาก GitHub:

```bash
# === วิธีที่ 1: ถ้า clone มา ===
cd ~/.claude/skills/hospital-ceo-agent
git pull origin main

# === วิธีที่ 2: ถ้าใช้ submodule ===
cd /path/to/your/project
git submodule update --remote .claude/skills/hospital-ceo-agent

# === วิธีที่ 3: ลบแล้ว clone ใหม่ (clean install) ===
# สำรอง knowledge ก่อน!
cp -r ~/.claude/skills/hospital-ceo-agent/knowledge ~/hospital-knowledge-backup
rm -rf ~/.claude/skills/hospital-ceo-agent
git clone https://github.com/ballbadboy/hospital-ceo-agent.git ~/.claude/skills/hospital-ceo-agent
# คืน knowledge กลับ
cp -r ~/hospital-knowledge-backup/* ~/.claude/skills/hospital-ceo-agent/knowledge/
```

### สำคัญ: สำรอง Knowledge ก่อนอัพเดท!

```bash
# knowledge/ เก็บข้อมูลเฉพาะ รพ. ของคุณ — ห้ามหาย!
cp -r ~/.claude/skills/hospital-ceo-agent/knowledge ~/hospital-knowledge-backup-$(date +%Y%m%d)
```

---

## <a name="uninstallation"></a>5. การถอนการติดตั้ง / Uninstallation

### 5.1 สำรองข้อมูลก่อนลบ (แนะนำ):

```bash
# === สำรอง knowledge (ข้อมูลการเรียนรู้เฉพาะ รพ.ของคุณ) ===
cp -r ~/.claude/skills/hospital-ceo-agent/knowledge ~/hospital-knowledge-backup-$(date +%Y%m%d)

# === สำรองทั้ง skill (ถ้าต้องการ) ===
cp -r ~/.claude/skills/hospital-ceo-agent ~/hospital-ceo-agent-backup-$(date +%Y%m%d)
```

### 5.2 ถอนการติดตั้ง:

```bash
# === ลบ skill ===
rm -rf ~/.claude/skills/hospital-ceo-agent

# === ตรวจสอบว่าลบแล้ว ===
ls ~/.claude/skills/hospital-ceo-agent
# ควรแสดง: No such file or directory
```

### 5.3 ถ้าใช้เป็น Submodule:

```bash
cd /path/to/your/project

# === ลบ submodule ===
git submodule deinit -f .claude/skills/hospital-ceo-agent
git rm -f .claude/skills/hospital-ceo-agent
rm -rf .git/modules/.claude/skills/hospital-ceo-agent
```

### 5.4 ทำความสะอาด (optional):

```bash
# ลบ backup เก่า (ถ้าไม่ต้องการแล้ว)
rm -rf ~/hospital-knowledge-backup-*
rm -rf ~/hospital-ceo-agent-backup-*
```

---

## <a name="troubleshooting"></a>6. การแก้ไขปัญหา / Troubleshooting

### ปัญหา: Skill ไม่ trigger

**สาเหตุ:** SKILL.md ไม่อยู่ในตำแหน่งที่ถูกต้อง

```bash
# ตรวจสอบตำแหน่ง
ls ~/.claude/skills/hospital-ceo-agent/SKILL.md

# ถ้าไม่เจอ — ตรวจสอบว่า copy ถูก directory:
find ~ -name "SKILL.md" -path "*/hospital-ceo-agent/*" 2>/dev/null
```

### ปัญหา: Agent อ่านไฟล์ไม่ได้

**สาเหตุ:** Permission หรือ path ผิด

```bash
# ตรวจสอบ permission
ls -la ~/.claude/skills/hospital-ceo-agent/agents/

# แก้ไข permission:
chmod -R 644 ~/.claude/skills/hospital-ceo-agent/*.md
chmod -R 755 ~/.claude/skills/hospital-ceo-agent/*/
```

### ปัญหา: Knowledge ไม่ถูกบันทึก

**สาเหตุ:** knowledge/ directory ไม่มี หรือไม่มี write permission

```bash
# สร้าง directory ถ้าไม่มี:
mkdir -p ~/.claude/skills/hospital-ceo-agent/knowledge

# ตรวจสอบ write permission:
touch ~/.claude/skills/hospital-ceo-agent/knowledge/test.md && rm ~/.claude/skills/hospital-ceo-agent/knowledge/test.md
echo "Write permission OK"
```

### ปัญหา: git pull มี conflict

```bash
# สำรอง knowledge ก่อน
cp -r ~/.claude/skills/hospital-ceo-agent/knowledge ~/hospital-knowledge-backup

# Reset แล้ว pull ใหม่
cd ~/.claude/skills/hospital-ceo-agent
git stash
git pull origin main
git stash pop  # ถ้ามี conflict ให้แก้ manually

# คืน knowledge
cp -r ~/hospital-knowledge-backup/* knowledge/
```
