---
name: line-mini-app
description: >
  ที่ปรึกษาการสร้าง LINE Mini App ด้วย LIFF SDK — ตั้งแต่สร้าง Channel, เขียนโค้ดบน StackBlitz,
  ดึงโปรไฟล์ผู้ใช้, ส่งข้อความ, แชร์, สแกน QR Code, เพิ่ม Shortcut หน้า Home Screen
  ใช้เมื่อผู้ใช้พิมพ์: LINE Mini App, LIFF, liff.init, มินิแอป, mini app, StackBlitz, สร้างแอปบน LINE, LIFF SDK, line developer, send message line, share target picker, QR code line
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Agent, WebFetch, WebSearch
---

# LINE Mini App Development Guide

> คู่มือสร้าง LINE Mini App แบบครบวงจร — ตั้งแต่เปิด Channel จนใช้งานบน LINE ได้จริง

**Source:** สกัดจาก YouTube video โดย SPARK Factor (โค้ชอ๋อง)

---

## Quick Reference

| Function | What It Does | ใช้ได้ที่ |
|----------|-------------|----------|
| `liff.init({liffId})` | เริ่มต้นใช้งาน LIFF SDK | ทุกที่ |
| `liff.getOS()` | เช็ค OS (android/ios/web) | ทุกที่ |
| `liff.getProfile()` | ดึง userId, displayName, pictureUrl, statusMessage | ต้อง Login |
| `liff.getDecodedIDToken().email` | ดึงอีเมลผู้ใช้ | ต้องขอ scope email |
| `liff.isInClient()` | เช็คว่าเปิดจากใน LINE หรือไม่ | ทุกที่ |
| `liff.isLoggedIn()` | เช็คว่า Login แล้วหรือยัง | ทุกที่ |
| `liff.login()` | Login (สำหรับ External Browser) | External Browser |
| `liff.logout()` | Logout | External Browser |
| `liff.sendMessage({type, text})` | ส่งข้อความเข้าแชท | In LINE App เท่านั้น |
| `liff.shareTargetPicker([msg])` | แชร์ข้อความ/รูปหาเพื่อน | ทั้ง In-App + Browser |
| `liff.scanCodeV2()` | เปิดกล้องสแกน QR Code | ทั้ง In-App + Browser (ต้อง Login) |
| `liff.openWindow({url, external})` | เปิดหน้าเว็บ | ทุกที่ ไม่ต้อง Login |
| `liff.closeWindow()` | ปิด Mini App กลับไปแชท | In LINE App |
| `liff.createShortcutOnHomeScreen({url})` | เพิ่ม Shortcut บน Home Screen | มือถือเท่านั้น (Verified) |
| `liff.getFriendship()` | เช็คสถานะเพื่อนกับ LINE OA | ต้อง Login |

---

## Knowledge Base

### Core Concepts

**LINE Mini App คืออะไร?**
- เป็น Web App ที่ทำงานบนแพลตฟอร์ม LINE — ลูกค้าไม่ต้องดาวน์โหลดแอปเพิ่ม แค่แอด LINE ก็ใช้ได้
- พัฒนาครั้งเดียว ใช้ได้ทั้ง iOS และ Android (เพราะเป็นเว็บ)
- ค่าพัฒนาถูกกว่าแอปแบบ Native มาก
- เปรียบเทียบ: LIFF = เวอร์ชัน 1, Mini App = เวอร์ชัน 2 (มีฟีเจอร์มากกว่า)

**Unverified vs Verified Mini App**

| Feature | Unverified | Verified |
|---------|-----------|----------|
| สร้างได้เลย | ✅ | ❌ (ต้องยื่นเอกสาร) |
| Service Message | ❌ | ✅ |
| Custom Path | ❌ | ✅ |
| Skip Consent | ❌ | ✅ |
| Add Shortcut to Home Screen | ❌ | ✅ |
| Common Profile Quick Field | ❌ | ✅ |
| Share Target Picker | ✅ | ✅ |
| Custom Action Button | ✅ | ✅ |
| แนะนำแอดเพื่อน | ✅ | ✅ |

**Service Message**
- ส่งข้อความแจ้งเตือนไปหาลูกค้าที่ interact กับ Mini App
- ส่งผ่าน LINE Mini App Notice (บล็อกไม่ได้!)
- ส่งได้เฉพาะข้อความแจ้งเตือน ไม่ใช่การตลาด
- ต้องเป็น Verified Mini App

**StackBlitz**
- Online Code Editor — เขียนโค้ดบนเว็บ ไม่ต้องติดตั้งอะไร
- Preview เว็บไซต์ได้ทันที
- ได้ URL สำหรับเอาไปใช้เป็น Endpoint ของ Mini App
- ต้อง Sign In (GitHub หรือ Google) ก่อนใช้งาน

### Key Terms / คำศัพท์สำคัญ

| Term | Meaning |
|------|---------|
| LIFF (LINE Frontend Framework) | SDK สำหรับพัฒนาเว็บแอปที่ทำงานบน LINE |
| LIFF ID | รหัสเฉพาะของ Mini App (อยู่หลัง miniapp.line.me/) |
| Provider | กลุ่มที่รวม Channel ต่างๆ (OA, Mini App ต้องอยู่ Provider เดียวกัน) |
| Channel | ตัวแอปพลิเคชันใน LINE Developer (Messaging API, Mini App, etc.) |
| Endpoint URL | URL ของเว็บแอปที่ Mini App จะเปิด |
| Scope | สิทธิ์ที่ขอจากผู้ใช้ (profile, openid, email, chat_message.write) |
| Consent | หน้าจอที่ลูกค้ากด "อนุญาต" ให้แอปเข้าถึงข้อมูล |
| isInClient | เปิดอยู่ในแอป LINE หรือเปล่า |
| External Browser | เปิดจาก Browser ภายนอก (Chrome, Safari) |
| Share Target Picker | ฟังก์ชันแชร์ข้อความ/รูปไปหาเพื่อนหรือกลุ่ม |
| CodeLab | แบบฝึกหัดออนไลน์จาก LINE (codelab.line.me) |

---

## Step-by-Step Workflows

### Workflow 1: ขอสิทธิ์สร้าง LINE Mini App (ทำครั้งเดียว)

#### Step 1: สร้าง Developer ID
- **ไปที่:** https://developers.line.biz
- **กด:** รูปโปรไฟล์มุมขวาบน → กดชื่อตัวเอง
- **จด:** Developer ID ที่แสดง

#### Step 2: ส่งอีเมลขอสิทธิ์
- **ส่งไปที่:** dl_api_th@linecop.com
- **ระบุ:** Developer ID + แจ้งว่าขอสิทธิ์สร้าง LINE Mini App Channel
- **รอ:** ประมาณ 5 วันทำการ

---

### Workflow 2: สร้าง Mini App Channel

#### Step 1: เข้า LINE Developer Console
- **ไปที่:** https://developers.line.biz → Console home
- **กด:** Provider ที่ต้องการ (ต้องเป็น Provider เดียวกับ LINE OA!)

#### Step 2: สร้าง Channel ใหม่
- **กด:** ปุ่ม "+" Create a new channel
- **เลือก:** LINE Mini App
- **กรอก:** ประเทศ, Channel icon (ไม่บังคับ), ชื่อ Channel
- **Note:** ห้ามใช้คำว่า "LINE" ในชื่อ (จะ error)

#### Step 3: Accept Terms
- **กด:** Agree → ตรวจสอบข้อมูล → Create
- **อ่าน:** Service agreement → Accept

---

### Workflow 3: ตั้งค่า StackBlitz + เชื่อมกับ Mini App

#### Step 1: Fork โปรเจค CodeLab
- **ไปที่:** codelab.line.me → เลือก "Getting Started with LINE Mini App" → Start
- **กด:** ลิงก์ StackBlitz ใน CodeLab
- **กด:** Fork (มุมซ้ายบน)

#### Step 2: Sign In StackBlitz
- **กด:** Sign In (มุมขวาบน)
- **เลือก:** GitHub หรือ Google account
- **Note:** ต้อง Sign In ก่อน ไม่งั้น URL จะเปิดจากข้างนอกไม่ได้

#### Step 3: Copy URL จาก StackBlitz
- **ดูที่:** แถบ URL ด้านขวา (preview pane) ของ StackBlitz
- **Copy:** URL ทั้งหมด

#### Step 4: ตั้ง Endpoint URL ใน LINE Developer
- **ไปที่:** LINE Developer → Channel → Web app settings
- **กด:** Developing → Endpoint URL → Edit
- **วาง:** URL จาก StackBlitz
- **กด:** Update

---

### Workflow 4: ติดตั้ง LIFF SDK + Init

#### Step 1: Uncomment LIFF SDK ใน index.html
- **ไปที่:** StackBlitz → index.html
- **ลบ:** เครื่องหมาย comment (`<!-- -->`) ที่ครอบ script tag ของ LIFF SDK
- **Result:** `<script src="https://cdn.jsdelivr.net/gh/niceguy0105/liff-sdk@latest/liff/edge/2/sdk.js"></script>`

#### Step 2: เพิ่ม liff.init() ใน index.js
- **ไปที่:** StackBlitz → index.js → ฟังก์ชัน main()
- **เพิ่ม:**
```javascript
async function main() {
  // Initialize LIFF SDK
  await liff.init({ liffId: "YOUR-LIFF-ID" });
}
```
- **LIFF ID:** Copy จาก Web app settings → ตัวเลขหลัง miniapp.line.me/

#### Step 3: ทดสอบด้วย liff.getOS()
- **เพิ่ม:** หลัง liff.init()
```javascript
switch (liff.getOS()) {
  case 'android':
    body.style.backgroundColor = '#d1f5d3';
    break;
  case 'ios':
    body.style.backgroundColor = '#eeeeee';
    break;
  case 'web':
    body.style.backgroundColor = '#195AEA';
    break;
}
```
- **ตรวจสอบ:** เปิดบนเว็บ → พื้นหลังต้องเป็นสีน้ำเงิน

---

### Workflow 5: ดึงโปรไฟล์ผู้ใช้

#### Step 1: เพิ่ม HTML สำหรับแสดงผล
- **ไปที่:** index.html → section id="profile"
- **เพิ่ม:** img tag + p tags สำหรับ userId, displayName, statusMessage, email

#### Step 2: เขียนฟังก์ชัน getUserProfile()
- **ไปที่:** index.js → ด้านล่างสุดของไฟล์
```javascript
async function getUserProfile() {
  const profile = await liff.getProfile();
  pictureUrl.src = profile.pictureUrl
    ? profile.pictureUrl
    : 'https://res.line-scdn.net/img/apis/ic_mini.png';
  userId.innerHTML = '<b>userId:</b> ' + profile.userId;
  statusMessage.innerHTML = '<b>statusMessage:</b> ' + profile.statusMessage;
  displayName.innerHTML = '<b>displayName:</b> ' + profile.displayName;
  email.innerHTML = '<b>email:</b> ' + liff.getDecodedIDToken().email;
}
```

#### Step 3: เรียกฟังก์ชันใน main()
- **เพิ่ม:** `getUserProfile();` ก่อน `main();`

#### Step 4: ขออีเมล (ถ้าต้องการ)
- **ไปที่:** LINE Developer → Basic Settings → เลื่อนลง → OpenID Connect
- **กด:** Email address permission → ใส่ policy URL → Submit
- **ไปที่:** Web app settings → เพิ่ม scope: openid, email
- **กด:** Update

---

### Workflow 6: Login/Logout สำหรับ External Browser

#### Step 1: เพิ่มปุ่มใน HTML
```html
<section id="button">
  <button id="btnLogIn">Log In</button>
  <button id="btnLogOut">Log Out</button>
</section>
```

#### Step 2: เขียน Logic ใน main()
```javascript
if (liff.isInClient()) {
  getUserProfile();
  btnSend.style.display = 'block';
} else {
  if (liff.isLoggedIn()) {
    btnLogIn.style.display = 'none';
    btnLogOut.style.display = 'block';
    getUserProfile();
  } else {
    btnLogIn.style.display = 'block';
    btnLogOut.style.display = 'none';
  }
}
```

#### Step 3: เพิ่ม Event Listeners
```javascript
btnLogIn.addEventListener('click', () => { liff.login(); });
btnLogOut.addEventListener('click', () => { liff.logout(); location.reload(); });
```

---

### Workflow 7: Send Message + Share Target Picker

#### Step 1: เปิด Scope
- **ไปที่:** Web app settings → Scope
- **เปิด:** chat_message.write + shareTargetPicker
- **กด:** Update

#### Step 2: Send Message (ใช้ได้เฉพาะใน LINE App)
```javascript
async function sendMessage() {
  if (liff.getContext().type !== 'external') {
    await liff.sendMessage([{
      type: 'text',
      text: 'ข้อความที่ต้องการส่ง'
    }]);
    liff.closeWindow(); // ปิด Mini App หลังส่ง
  }
}
btnSend.addEventListener('click', sendMessage);
```
- **Note:** แสดงปุ่มเฉพาะ `liff.isInClient()` เท่านั้น

#### Step 3: Share Target Picker (ใช้ได้ทุกที่)
```javascript
async function shareMessage() {
  await liff.shareTargetPicker([{
    type: 'image',
    originalContentUrl: 'https://your-image-url.png',
    previewImageUrl: 'https://your-preview-url.png',
  }]);
}
btnShare.addEventListener('click', shareMessage);
```

---

### Workflow 8: QR Code Reader

#### Step 1: เปิด Scan QR
- **ไปที่:** Web app settings → Options → Scan QR → เปิด

#### Step 2: เขียนฟังก์ชัน
```javascript
async function scanCode() {
  const result = await liff.scanCodeV2();
  code.innerHTML = '<b>Code:</b> ' + result.value;
}
btnScanCode.addEventListener('click', scanCode);
```
- ใช้ได้ทั้ง In-App + External Browser (ต้อง Login)

---

### Workflow 9: Add Shortcut to Home Screen (Verified Only)

#### Step 1: เพิ่มปุ่ม
```html
<button id="btnShortcut">Add Shortcut</button>
```

#### Step 2: เขียนฟังก์ชัน
```javascript
btnShortcut.addEventListener('click', () => {
  liff.createShortcutOnHomeScreen({
    url: 'https://miniapp.line.me/YOUR-LIFF-ID'
  });
});
```
- **Note:** ใช้ได้บนมือถือเท่านั้น (ไม่ทำงานบน Desktop)
- **Note:** Production ต้องเป็น Verified Mini App (Developing mode ทดสอบได้)

---

### Workflow 10: เชื่อม LINE OA + เช็ค Friendship

#### Step 1: เชื่อม LINE OA
- **ไปที่:** LINE Developer → Basic Settings → Art Bin Option
- **กด:** Edit → เลือก LINE OA
- **กด:** Update

#### Step 2: เขียนฟังก์ชัน
```javascript
async function getFriendship() {
  let msg = "Hooray! You and our chatbot are friend.";
  const friend = await liff.getFriendship();
  if (!friend.friendFlag) {
    msg = '<a href="https://line.me/R/ti/p/YOUR-BOT-ID">Follow our chatbot here!</a>';
  }
  friendShip.innerHTML = msg;
}
```

---

## UI Navigation Guide

### Main Menu Structure
```
LINE Developer Console (developers.line.biz)
├── Console home
│   └── Providers (ซ้ายมือ)
│       └── [Provider name]
│           ├── Channels tab
│           │   ├── [Mini App Channel]
│           │   │   ├── Basic settings
│           │   │   │   ├── Channel info
│           │   │   │   ├── OpenID Connect (ล่างสุด) → Email permission
│           │   │   │   └── Art Bin Option → Link LINE OA
│           │   │   ├── Web app settings
│           │   │   │   ├── LIFF URL (auto-generated)
│           │   │   │   ├── LIFF app name
│           │   │   │   ├── Endpoint URL → ใส่ URL จาก StackBlitz
│           │   │   │   ├── Scope (profile, openid, email, chat_message.write)
│           │   │   │   ├── shareTargetPicker toggle
│           │   │   │   └── Options → Scan QR toggle
│           │   │   └── Roles / Settings
│           │   └── [Messaging API Channel]
│           └── + Create a new channel
└── Profile (มุมขวาบน) → Developer ID
```

### StackBlitz Project Structure
```
LINE MINI App Quickstart/
├── src/
│   └── styles/
├── index.html       ← หน้าเว็บ (UI elements, buttons)
├── index.js         ← Logic ทั้งหมด (LIFF functions)
├── style.css        ← Styling
└── package.json
```

### Common Paths

| Task | Navigation Path |
|------|----------------|
| สร้าง Mini App Channel | Console → Provider → "+" → LINE Mini App |
| ตั้ง Endpoint URL | Channel → Web app settings → Endpoint URL → Edit |
| เปิด Email permission | Channel → Basic settings → OpenID Connect → Email |
| เพิ่ม Scope | Channel → Web app settings → Scope → เลือก → Update |
| เปิด Share Target Picker | Channel → Web app settings → shareTargetPicker → toggle ON |
| เปิด QR Scanner | Channel → Web app settings → Options → Scan QR → toggle ON |
| เชื่อม LINE OA | Channel → Basic settings → Art Bin Option → Edit → เลือก OA |
| ดู Developer ID | Profile (มุมขวาบน) → ชื่อตัวเอง |

---

## Settings & Configuration

| Setting | Where | Recommended Value | Why |
|---------|-------|------------------|-----|
| Endpoint URL | Web app settings | URL จาก StackBlitz/Server | ผูก Mini App กับเว็บแอป |
| Scope: profile | Web app settings | ✅ เปิด | ดึงข้อมูลผู้ใช้ |
| Scope: openid | Web app settings | ✅ เปิด | ต้องใช้คู่กับ email |
| Scope: email | Web app settings | ✅ เปิด | ดึงอีเมลผู้ใช้ |
| Scope: chat_message.write | Web app settings | ✅ เปิด | ส่งข้อความ |
| shareTargetPicker | Web app settings | ✅ เปิด | แชร์ข้อความ |
| Scan QR | Web app settings → Options | ✅ เปิด | สแกน QR Code |
| Email permission | Basic settings → OpenID Connect | ✅ เปิด + policy URL | ขอข้อมูลอีเมล |

---

## Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| กดสร้าง Mini App Channel ไม่ได้ | ยังไม่ได้ขอสิทธิ์ | ส่งอีเมลไป dl_api_th@linecop.com พร้อม Developer ID |
| ชื่อ Channel error | ใช้คำว่า "LINE" ในชื่อ | เปลี่ยนชื่อไม่ให้มีคำว่า LINE |
| เปิด URL จาก StackBlitz ไม่ได้ | ยังไม่ได้ Sign In | Sign In StackBlitz ด้วย GitHub/Google |
| เปิดบน Desktop แล้วค่าไม่ขึ้น | ยังไม่ได้ Login LIFF | เพิ่มปุ่ม Login + เขียน liff.login() |
| ปุ่ม Send Message ไม่แสดงบน Desktop | ปกติ — ใช้ได้เฉพาะใน LINE App | เช็ค liff.isInClient() แล้วแสดงปุ่มเฉพาะใน App |
| ดึงอีเมลไม่ได้ | ยังไม่ได้เปิด scope email | เปิด OpenID Connect + เพิ่ม scope openid, email |
| Consent ขึ้นใหม่ | เพิ่ม scope ใหม่ | ปกติ — ลูกค้าต้อง consent ทุกครั้งที่เพิ่ม scope |
| Mini App ไม่ link กับ LINE OA | คนละ Provider | ต้องอยู่ Provider เดียวกัน (ย้าย Channel ข้าม Provider ไม่ได้) |
| Shortcut ไม่ทำงานบน Desktop | ฟีเจอร์สำหรับมือถือเท่านั้น | ทดสอบบนมือถือ |
| Shortcut ไม่ทำงานใน Production | ต้องเป็น Verified Mini App | ยื่นขอ Verify กับ LINE |

---

## Pro Tips จากผู้สอน

1. **Provider เดียวกัน!** Mini App + LINE OA ต้องอยู่ Provider เดียวกัน — วางแผนโครงสร้างก่อนสร้าง เพราะย้ายข้าม Provider ไม่ได้
2. **StackBlitz = สะดวกมาก** ไม่ต้องติดตั้ง Node.js หรืออะไรเลย เขียนโค้ดแล้ว preview ทันที ได้ URL ไปใช้เลย
3. **เช็ค isInClient() เสมอ** บางฟังก์ชันใช้ได้เฉพาะใน LINE App (sendMessage) บางอันใช้ได้ทุกที่ (shareTargetPicker) — ต้องเช็คแล้วแสดง UI ให้เหมาะสม
4. **Shortcut to Home Screen** ฟีเจอร์นี้ทรงพลังมาก ทำให้ลูกค้าเปิด Mini App ได้จากหน้า Home เหมือนมีแอปจริง ไม่ต้องเข้า LINE ก่อน
5. **Service Message บล็อกไม่ได้** ถ้าลูกค้า interact กับ Mini App แล้ว คุณส่งแจ้งเตือนได้ผ่าน LINE Mini App Notice — ลูกค้าบล็อกไม่ได้
6. **LIFF กำลังเปลี่ยนเป็น Mini App** ในอนาคต LIFF จะค่อยๆ convert มาเป็น Mini App — ควรเริ่มเรียนรู้ตั้งแต่ตอนนี้
7. **ปิด Mini App หลังส่งข้อความ** เพิ่ม `liff.closeWindow()` หลัง sendMessage สำเร็จ เพื่อให้ลูกค้าเห็นข้อความในแชททันที

---

## FAQ

**Q: ต้องเป็น Developer ถึงจะสร้าง Mini App ได้มั้ย?**
A: ต้องมีความรู้ HTML/JavaScript พื้นฐาน แต่ด้วย StackBlitz + CodeLab ของ LINE ทำให้เริ่มต้นได้ง่ายมาก

**Q: Mini App กับ LIFF ต่างกันยังไง?**
A: LIFF เป็นเวอร์ชัน 1, Mini App เป็นเวอร์ชัน 2 — Mini App มีฟีเจอร์เพิ่ม เช่น Service Message, Shortcut, Custom Path

**Q: ค่าใช้จ่ายในการสร้าง Mini App?**
A: ตัว LINE Developer Console + LIFF SDK ฟรี ค่าใช้จ่ายหลักคือค่า hosting เว็บแอป (StackBlitz ใช้ทดสอบฟรี)

**Q: ต้อง Verify Mini App ถึงจะใช้งานได้มั้ย?**
A: Unverified ก็ใช้งานได้ แต่จะไม่มีฟีเจอร์ขั้นสูง (Service Message, Shortcut, Custom Path)

**Q: รอขอสิทธิ์สร้าง Mini App นานแค่ไหน?**
A: ประมาณ 5 วันทำการ ส่งอีเมลไป dl_api_th@linecop.com พร้อม Developer ID

**Q: ทำไมเปิดบน Desktop แล้วค่าไม่ขึ้น?**
A: Desktop = External Browser ต้อง Login ก่อน เพิ่มปุ่ม Login + เขียน liff.login()

---

## Source Attribution

| Field | Value |
|-------|-------|
| Video | [สอนทำ LINE MINI APP แบบง่าย ทำตามขั้นตอนตั้งแต่ต้นจนจบ](https://youtu.be/yIjqPUX3-ws) |
| Channel | SPARK Factor |
| Instructor | โค้ชอ๋อง (Coach Ong) |
| Duration | 52:37 |
| Extracted | 2026-03-25 |
| Tool | YouTube Skill Extractor by Claude Code |

> **Note:** ความรู้ในเอกสารนี้สกัดจาก video ต้นทาง สงวนสิทธิ์ตามกฎหมายลิขสิทธิ์
> การใช้งานเป็นไปในลักษณะ "knowledge extraction" เพื่อการศึกษาและการทำงาน
