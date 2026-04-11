#!/bin/bash
# skill-manager — จัดการ skills สำหรับ GEO-Marketing-Suite
# ใช้งาน: ./skill-manager.sh [คำสั่ง] [ตัวเลือก]

set -e

SKILLS_DIR="$HOME/.claude/skills"
REPOS_DIR="$HOME/.skills"
REGISTRY="$SKILLS_DIR/skills-registry.json"
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

# ─── ช่วยเหลือ ────────────────────────────────────────────
show_help() {
  echo ""
  echo "  skill-manager — จัดการ skills สำหรับ GEO-Marketing-Suite"
  echo ""
  echo "  คำสั่ง:"
  echo "    list                    แสดง skills ทั้งหมด (แยกตามหมวด)"
  echo "    list <หมวด>             แสดง skills ในหมวดที่เลือก"
  echo "    categories              แสดงหมวดหมู่ทั้งหมด"
  echo "    search <คำค้นหา>        ค้นหา skill"
  echo "    status                  ตรวจสถานะ skills (linked/missing)"
  echo "    install <repo/skill>    ติดตั้ง skill จาก GitHub"
  echo "    remove <ชื่อ-skill>     ลบ skill"
  echo "    update                  อัพเดต skills จาก repos ต้นทาง"
  echo "    update <หมวด>           อัพเดตเฉพาะหมวด"
  echo "    count                   นับจำนวน skills"
  echo "    ads                     แสดง Ads API integrations"
  echo "    doctor                  ตรวจสุขภาพระบบ"
  echo ""
  echo "  ตัวอย่าง:"
  echo "    ./skill-manager.sh list"
  echo "    ./skill-manager.sh list seo"
  echo "    ./skill-manager.sh search audit"
  echo "    ./skill-manager.sh install firecrawl/cli"
  echo "    ./skill-manager.sh remove popup-cro"
  echo "    ./skill-manager.sh update"
  echo "    ./skill-manager.sh status"
  echo ""
}

# ─── นับ skills ────────────────────────────────────────────
cmd_count() {
  local total=0
  local categories=$(python3 -c "
import json
with open('$REGISTRY') as f:
    data = json.load(f)
for cat, info in data['categories'].items():
    count = len(info['skills'])
    print(f'{cat}|{count}|{info[\"description\"]}')
")
  echo ""
  echo -e "  ${CYAN}━━━ จำนวน Skills แยกตามหมวด ━━━${NC}"
  echo ""
  printf "  %-20s %-6s %s\n" "หมวด" "จำนวน" "คำอธิบาย"
  printf "  %-20s %-6s %s\n" "────" "─────" "──────────"
  while IFS='|' read -r cat count desc; do
    printf "  %-20s %-6s %s\n" "$cat" "$count" "$desc"
    total=$((total + count))
  done <<< "$categories"
  echo ""
  echo -e "  ${GREEN}รวมทั้งหมด: $total skills${NC}"
  
  local integrations=$(python3 -c "
import json
with open('$REGISTRY') as f:
    data = json.load(f)
print(len(data.get('integrations', {}).get('files', {})))
")
  echo -e "  ${GREEN}API Integrations: $integrations${NC}"
  echo ""
}

# ─── แสดงหมวดหมู่ ────────────────────────────────────────
cmd_categories() {
  echo ""
  echo -e "  ${CYAN}━━━ หมวดหมู่ Skills ━━━${NC}"
  echo ""
  python3 -c "
import json
with open('$REGISTRY') as f:
    data = json.load(f)
for cat, info in data['categories'].items():
    count = len(info['skills'])
    source = info.get('source', 'unknown')
    print(f'  {cat:<20} {count:>3} skills  ({source})')
    print(f'    {info[\"description\"]}')
    print()
"
}

# ─── แสดง skills ────────────────────────────────────────────
cmd_list() {
  local category="$1"
  echo ""
  
  if [ -z "$category" ]; then
    echo -e "  ${CYAN}━━━ Skills ทั้งหมด ━━━${NC}"
    echo ""
    python3 -c "
import json
with open('$REGISTRY') as f:
    data = json.load(f)
for cat, info in data['categories'].items():
    print(f'  \033[1;33m■ {info[\"description\"]}\033[0m')
    for skill in info['skills']:
        # ตรวจว่ามี skill อยู่จริงไหม
        import os
        path = os.path.expanduser(f'~/.claude/skills/{skill}')
        exists = '✓' if os.path.exists(path) else '✗'
        color = '\033[0;32m' if exists == '✓' else '\033[0;31m'
        print(f'    {color}{exists}\033[0m {skill}')
    print()
"
  else
    python3 -c "
import json, os
with open('$REGISTRY') as f:
    data = json.load(f)
cat = '$category'
if cat in data['categories']:
    info = data['categories'][cat]
    print(f'  \033[1;33m■ {info[\"description\"]}\033[0m')
    print(f'  แหล่งที่มา: {info.get(\"source\", \"unknown\")}')
    print()
    for skill in info['skills']:
        path = os.path.expanduser(f'~/.claude/skills/{skill}')
        exists = '✓' if os.path.exists(path) else '✗'
        color = '\033[0;32m' if exists == '✓' else '\033[0;31m'
        print(f'    {color}{exists}\033[0m {skill}')
    print()
else:
    print(f'  ไม่พบหมวด: {cat}')
    print(f'  หมวดที่มี: {list(data[\"categories\"].keys())}')
"
  fi
}

# ─── ค้นหา skill ────────────────────────────────────────────
cmd_search() {
  local query="$1"
  if [ -z "$query" ]; then
    echo "  ใช้: ./skill-manager.sh search <คำค้นหา>"
    return
  fi
  echo ""
  echo -e "  ${CYAN}━━━ ผลค้นหา: \"$query\" ━━━${NC}"
  echo ""
  python3 -c "
import json, os
with open('$REGISTRY') as f:
    data = json.load(f)
query = '$query'.lower()
found = 0
for cat, info in data['categories'].items():
    for skill in info['skills']:
        if query in skill.lower() or query in info['description'].lower():
            path = os.path.expanduser(f'~/.claude/skills/{skill}')
            exists = '✓' if os.path.exists(path) else '✗'
            color = '\033[0;32m' if exists == '✓' else '\033[0;31m'
            print(f'  {color}{exists}\033[0m {skill:<30} [{cat}]')
            found += 1
if found == 0:
    print(f'  ไม่พบ skill ที่ตรงกับ \"{query}\"')
else:
    print(f'\n  พบ {found} skills')
"
}

# ─── ตรวจสถานะ ────────────────────────────────────────────
cmd_status() {
  echo ""
  echo -e "  ${CYAN}━━━ สถานะ Skills ━━━${NC}"
  echo ""
  python3 -c "
import json, os
with open('$REGISTRY') as f:
    data = json.load(f)
ok = 0
missing = 0
for cat, info in data['categories'].items():
    for skill in info['skills']:
        path = os.path.expanduser(f'~/.claude/skills/{skill}')
        if os.path.exists(path):
            ok += 1
        else:
            missing += 1
            print(f'  \033[0;31m✗ MISSING\033[0m {skill} [{cat}]')

print()
print(f'  \033[0;32m✓ พร้อมใช้: {ok}\033[0m')
if missing > 0:
    print(f'  \033[0;31m✗ ขาดหาย: {missing}\033[0m')
else:
    print(f'  \033[0;32m✓ ครบทุก skill!\033[0m')
"
}

# ─── ลบ skill ────────────────────────────────────────────
cmd_remove() {
  local skill="$1"
  if [ -z "$skill" ]; then
    echo "  ใช้: ./skill-manager.sh remove <ชื่อ-skill>"
    return
  fi
  
  local path="$SKILLS_DIR/$skill"
  if [ -L "$path" ]; then
    rm "$path"
    echo -e "  ${GREEN}✓ ลบ symlink: $skill${NC}"
  elif [ -d "$path" ]; then
    echo -e "  ${YELLOW}⚠ $skill เป็น folder (ไม่ใช่ symlink) — ลบด้วยมือ: rm -rf $path${NC}"
  else
    echo -e "  ${RED}✗ ไม่พบ: $skill${NC}"
  fi
}

# ─── ติดตั้ง skill จาก GitHub ────────────────────────────────
cmd_install() {
  local repo="$1"
  if [ -z "$repo" ]; then
    echo "  ใช้: ./skill-manager.sh install <owner/repo>"
    echo "  ตัวอย่าง: ./skill-manager.sh install coreyhaines31/marketingskills"
    return
  fi
  
  local repo_name=$(basename "$repo")
  local clone_dir="$REPOS_DIR/$repo_name"
  
  if [ -d "$clone_dir" ]; then
    echo -e "  ${YELLOW}⚠ $repo_name มีอยู่แล้วใน $REPOS_DIR${NC}"
    echo "  กำลังอัพเดต..."
    cd "$clone_dir" && git pull 2>&1 | tail -3
  else
    echo "  กำลัง clone $repo..."
    git clone "https://github.com/$repo.git" "$clone_dir" 2>&1 | tail -3
  fi
  
  if [ -d "$clone_dir/skills" ]; then
    echo ""
    echo "  Skills ที่พบ:"
    for skill_dir in "$clone_dir/skills"/*/; do
      local skill_name=$(basename "$skill_dir")
      echo -e "    ${GREEN}✓${NC} $skill_name"
      ln -sf "$skill_dir" "$SKILLS_DIR/$skill_name" 2>/dev/null
    done
    echo ""
    echo -e "  ${GREEN}✓ ติดตั้งเสร็จ — link ไว้ใน $SKILLS_DIR/${NC}"
  else
    echo -e "  ${YELLOW}⚠ ไม่พบ skills/ folder ใน repo นี้${NC}"
  fi
}

# ─── อัพเดต skills ────────────────────────────────────────
cmd_update() {
  local category="$1"
  echo ""
  echo -e "  ${CYAN}━━━ อัพเดต Skills ━━━${NC}"
  echo ""
  
  if [ -z "$category" ]; then
    # อัพเดตทุก repo
    for repo_dir in "$REPOS_DIR"/*/; do
      local repo_name=$(basename "$repo_dir")
      echo -n "  อัพเดต $repo_name... "
      cd "$repo_dir" && git pull --quiet 2>/dev/null && echo -e "${GREEN}✓${NC}" || echo -e "${RED}✗${NC}"
    done
  else
    # อัพเดตเฉพาะ repo ของหมวดนั้น
    local repo=$(python3 -c "
import json
with open('$REGISTRY') as f:
    data = json.load(f)
cat = '$category'
if cat in data['categories']:
    print(data['categories'][cat].get('repo', ''))
")
    if [ -n "$repo" ]; then
      local expanded=$(eval echo "$repo")
      echo -n "  อัพเดต $(basename $expanded)... "
      cd "$expanded" && git pull --quiet 2>/dev/null && echo -e "${GREEN}✓${NC}" || echo -e "${RED}✗${NC}"
    else
      echo -e "  ${YELLOW}หมวด '$category' ไม่มี repo ที่อัพเดตได้${NC}"
    fi
  fi
  echo ""
}

# ─── Ads API ────────────────────────────────────────────
cmd_ads() {
  echo ""
  echo -e "  ${CYAN}━━━ Ads API Integrations ━━━${NC}"
  echo ""
  python3 -c "
import json, os
with open('$REGISTRY') as f:
    data = json.load(f)
integ = data.get('integrations', {}).get('files', {})
for name, path in integ.items():
    full = os.path.expanduser(f'~/.claude/skills/{path}')
    # ตรวจจาก geo-push ด้วย
    exists = os.path.exists(full) or os.path.exists(f'/tmp/geo-push/{path}')
    status = '✓' if exists else '✗'
    color = '\033[0;32m' if exists else '\033[0;31m'
    print(f'  {color}{status}\033[0m {name:<25} {path}')
print()
print('  วิธีใช้: อ่าน tools/integrations/<name>.md แล้วทำตาม API docs')
print('  ต้องตั้งค่า OAuth/API key ก่อนใช้งานจริง')
"
  echo ""
}

# ─── Doctor ────────────────────────────────────────────
cmd_doctor() {
  echo ""
  echo -e "  ${CYAN}━━━ ตรวจสุขภาพระบบ ━━━${NC}"
  echo ""
  
  # ตรวจ directories
  echo "  ตรวจ directories:"
  for dir in "$SKILLS_DIR" "$REPOS_DIR" "$HOME/.config/opencode/agents/marketing"; do
    if [ -d "$dir" ]; then
      echo -e "    ${GREEN}✓${NC} $dir"
    else
      echo -e "    ${RED}✗${NC} $dir"
    fi
  done
  echo ""
  
  # ตรวจ registry
  echo "  ตรวจ registry:"
  if [ -f "$REGISTRY" ]; then
    echo -e "    ${GREEN}✓${NC} skills-registry.json"
  else
    echo -e "    ${RED}✗${NC} skills-registry.json — ไม่พบ!"
  fi
  echo ""
  
  # ตรวจ repos
  echo "  ตรวจ repos ที่ clone:"
  for repo_dir in "$REPOS_DIR"/*/; do
    local repo_name=$(basename "$repo_dir")
    echo -e "    ${GREEN}✓${NC} $repo_name"
  done
  echo ""
  
  # ตรวจ Python
  echo "  ตรวจเครื่องมือ:"
  python3 --version >/dev/null 2>&1 && echo -e "    ${GREEN}✓${NC} Python3" || echo -e "    ${RED}✗${NC} Python3"
  python3 -c "import reportlab" >/dev/null 2>&1 && echo -e "    ${GREEN}✓${NC} ReportLab (PDF)" || echo -e "    ${YELLOW}⚠${NC} ReportLab — pip install reportlab"
  git --version >/dev/null 2>&1 && echo -e "    ${GREEN}✓${NC} Git" || echo -e "    ${RED}✗${NC} Git"
  echo ""
  
  # นับ skills
  cmd_count
}

# ─── Main ────────────────────────────────────────────────
case "${1:-help}" in
  list)       cmd_list "$2" ;;
  categories) cmd_categories ;;
  search)     cmd_search "$2" ;;
  status)     cmd_status ;;
  install)    cmd_install "$2" ;;
  remove)     cmd_remove "$2" ;;
  update)     cmd_update "$2" ;;
  count)      cmd_count ;;
  ads)        cmd_ads ;;
  doctor)     cmd_doctor ;;
  help|--help|-h) show_help ;;
  *)          echo "  คำสั่งไม่ถูกต้อง: $1"; show_help ;;
esac
