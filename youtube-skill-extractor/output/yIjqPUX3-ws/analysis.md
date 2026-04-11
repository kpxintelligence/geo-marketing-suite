# Video Analysis: สอนทำ LINE MINI APP แบบง่าย ทำตามขั้นตอนตั้งแต่ต้นจนจบ

**Channel:** SPARK Factor
**Instructor:** โค้ชอ๋อง (Coach Ong)
**Duration:** 52:37
**Topic:** LINE Mini App Development (LIFF SDK + CodeLab)
**Language:** Thai

## Key Concepts Learned

1. LINE Mini App เป็น Web App ที่ทำงานบน LINE — ไม่ต้องให้ลูกค้าดาวน์โหลดแอปแยก
2. พัฒนาครั้งเดียว ใช้ได้ทั้ง iOS และ Android (เพราะเป็น Web App)
3. Mini App แบ่งเป็น **Unverified** (ใช้ได้เลย) กับ **Verified** (ต้องยื่นเอกสาร แต่ได้ฟีเจอร์เพิ่ม)
4. ใช้ LIFF SDK (LINE Frontend Framework) เป็นตัวเชื่อมระหว่างเว็บแอปกับ LINE
5. StackBlitz เป็น Online Code Editor ที่ใช้เขียนและ deploy เว็บแอปได้โดยไม่ต้องติดตั้งอะไรบนเครื่อง

## Step-by-Step Procedure

### Step 1: ทำความเข้าใจ LINE Mini App
- **Visual:** Slide อธิบาย concept
- **Key point:** Mini App = Web App ที่ทำงานบน LINE, ไม่ต้องดาวน์โหลด, พัฒนาครั้งเดียวใช้ทั้ง iOS/Android
- **Unverified vs Verified:** Unverified สร้างได้เลย แต่ Verified ต้องยื่นเอกสาร ได้ฟีเจอร์เพิ่ม (Service Message, Shortcut, Custom Path)

### Step 2: เปิด Mini App Channel บน LINE Developer
- **Visual:** LINE Developers Console → Provider → Create New Channel
- **Location:** https://developers.line.biz → Console → Provider → "+" Create New Channel → LINE Mini App
- **Action:** เลือก Provider เดียวกับ LINE OA (สำคัญมาก!)
- **Note:** ครั้งแรกต้องขอสิทธิ์ก่อน — ส่งอีเมลไปที่ dl_api_th@linecop.com พร้อม Developer ID (รอ ~5 วัน)
- **Developer ID:** กดรูปโปรไฟล์มุมขวาบน → กดชื่อตัวเอง → เห็น Developer ID
- **Warning:** ห้ามใช้คำว่า "LINE" ในชื่อ Channel (จะ error)
- **Warning:** ไม่สามารถย้าย Channel ข้าม Provider ได้

### Step 3: Fork โปรเจคบน StackBlitz
- **Visual:** StackBlitz editor แสดงไฟล์ index.html, index.js, style.css
- **Location:** เปิดลิงก์ CodeLab → กดปุ่ม Fork
- **Action:** ต้อง Sign In ก่อน (GitHub หรือ Google) → กด Run
- **Note:** หลัง Sign In URL จะเปิดได้จากข้างนอก StackBlitz

### Step 4: ตั้งค่า Web App Settings
- **Visual:** LINE Developer Console → Web app settings page
- **Location:** LINE Developer → Channel → Web app settings
- **Action:** Copy URL จาก StackBlitz → วางใน Endpoint URL ของ Developing
- **Fields:** LIFF URL (auto), LIFF app name, Endpoint URL (ต้องใส่ URL จาก StackBlitz)

### Step 5: ติดตั้ง LIFF SDK + liff.init()
- **Visual:** StackBlitz editor แสดง index.html และ index.js
- **Action 1:** ไปที่ index.html → Uncomment บรรทัด LIFF SDK script tag
- **Action 2:** ไปที่ index.js → ในฟังก์ชัน main() → เพิ่ม `await liff.init({ liffId: "YOUR-LIFF-ID" })`
- **LIFF ID:** Copy จาก Web app settings → อยู่หลัง miniapp.line.me/

### Step 6: ตรวจสอบ OS ด้วย liff.getOS()
- **Visual:** Code แสดง switch statement
- **Action:** เพิ่มหลัง liff.init() → switch (liff.getOS()) → android: สีเขียว, ios: สีเทา, web: สีน้ำเงิน
- **Result:** Background เปลี่ยนสีตาม OS ที่เปิด

### Step 7: ดึงข้อมูลโปรไฟล์ผู้ใช้ (liff.getProfile)
- **Visual:** Phone simulator แสดง userId, displayName, statusMessage, email
- **Action 1:** เพิ่ม section profile ใน index.html (img, p tags สำหรับ userId, displayName, etc.)
- **Action 2:** เขียนฟังก์ชัน getUserProfile() ใน index.js ที่ใช้ liff.getProfile()
- **Action 3:** เรียก getUserProfile() ใน main()
- **Note:** ต้องเปิดจากมือถือ/LINE ถึงจะดึงข้อมูลได้ (Desktop ต้อง login ก่อน)

### Step 8: ขออีเมลเพิ่มเติม
- **Visual:** LINE Developer Console → Basic Settings → OpenID Connect
- **Location:** LINE Developer → Basic Settings → เลื่อนลงสุด → OpenID Connect
- **Action 1:** กดเปิด Email address permission (ต้องใส่ policy URL)
- **Action 2:** ไปที่ Web app settings → เพิ่ม scope: openid + email
- **Action 3:** เพิ่ม `email.innerHTML = liff.getDecodedIDToken().email` ใน getUserProfile()
- **Note:** ลูกค้าต้อง consent ใหม่หลังเพิ่ม scope

### Step 9: เพิ่ม Login/Logout สำหรับ External Browser
- **Visual:** Code แสดง liff.isInClient(), liff.isLoggedIn(), liff.login(), liff.logout()
- **Action 1:** เพิ่มปุ่ม Login/Logout ใน index.html
- **Action 2:** เขียน logic: ถ้า isInClient → getUserProfile เลย, ถ้าไม่ → เช็ค isLoggedIn → แสดงปุ่มตาม
- **Action 3:** เพิ่ม event listener สำหรับปุ่ม login (liff.login()) และ logout (liff.logout())

### Step 10: Send Message (liff.sendMessage)
- **Visual:** Web app แสดงปุ่ม Send Message
- **Action 1:** เปิด scope "chat_message.write" ใน Web app settings
- **Action 2:** เพิ่มปุ่ม Send Message ใน index.html
- **Action 3:** เขียนฟังก์ชัน sendMessage() → liff.sendMessage({type: 'text', text: '...'})
- **Action 4:** เพิ่ม listener: btnSend.addEventListener('click', sendMessage)
- **Note:** ใช้ได้เฉพาะใน LINE App (isInClient) — ไม่ทำงานบน External Browser

### Step 11: Share Target Picker (liff.shareTargetPicker)
- **Visual:** CodeLab page + code
- **Action 1:** เปิด shareTargetPicker ใน Web app settings
- **Action 2:** เขียนฟังก์ชัน shareMessage() → liff.shareTargetPicker([{type: 'image', ...}])
- **Note:** ใช้ได้ทั้งบน External Browser และ In Client

### Step 12: QR Code Reader (liff.scanCodeV2)
- **Visual:** CodeLab page แสดง Scan QR option
- **Action 1:** เปิด Scan QR ใน Web app settings
- **Action 2:** เพิ่ม section feature + ปุ่ม Scan Code ใน index.html
- **Action 3:** เขียนฟังก์ชัน scanCode() → result = await liff.scanCodeV2() → แสดง result.value
- **Note:** ใช้ได้ทั้งบน Client และ External Browser (ต้อง Login)

### Step 13: Open Window (liff.openWindow)
- **Action:** liff.openWindow({url: '...', external: true/false})
- **Note:** external: true → เปิด Browser ภายนอก, false → เปิด In-App Browser
- ใช้ได้ทุกกรณี ไม่ต้อง Login

### Step 14: Close Mini App (liff.closeWindow)
- **Action:** เพิ่ม liff.closeWindow() หลัง sendMessage สำเร็จ
- **Result:** หลังส่งข้อความ Mini App จะปิดอัตโนมัติ กลับไปหน้าแชท

### Step 15: Add Shortcut to Home Screen
- **Visual:** CodeLab Step 11
- **Action:** liff.createShortcutOnHomeScreen({url: 'https://miniapp.line.me/YOUR-LIFF-ID'})
- **Note:** ต้องเป็น Verified Mini App ถึงจะใช้ใน Production (แต่ Developing mode ทดสอบได้)
- ใช้ได้บนมือถือเท่านั้น (ไม่ทำงานบน Desktop)

### Step 16: เชื่อมต่อ LINE OA + เช็คสถานะ Friendship
- **Visual:** LINE Developer → Basic Settings → Art Bin Option
- **Action 1:** ไปที่ Basic Settings → เลือก LINE OA ที่ต้องการเชื่อม
- **Action 2:** เขียน getFriendship() → liff.getFriendship() → เช็ค friendFlag
- **Action 3:** ถ้าไม่เป็นเพื่อน → แสดงลิงก์เพิ่มเพื่อน

## Settings & Configuration

| Setting | Value | Why |
|---------|-------|-----|
| Endpoint URL | URL จาก StackBlitz | ผูก Mini App กับเว็บแอปของเรา |
| Scope: profile | เปิด | ดึงข้อมูลผู้ใช้พื้นฐาน |
| Scope: openid | เปิด | ต้องใช้คู่กับ email |
| Scope: email | เปิด | ดึงอีเมลผู้ใช้ |
| Scope: chat_message.write | เปิด | ส่งข้อความเข้าแชท |
| shareTargetPicker | เปิด | แชร์ข้อความให้เพื่อน |
| Scan QR | เปิด | ใช้ QR Code Reader |

## Common Mistakes & Solutions

| Mistake | Solution |
|---------|----------|
| ใช้คำว่า "LINE" ในชื่อ Channel | เปลี่ยนชื่อไม่ให้มีคำว่า LINE |
| สร้าง Mini App คนละ Provider กับ LINE OA | ต้องอยู่ Provider เดียวกัน (ย้ายไม่ได้) |
| เปิดเว็บบน Desktop แต่ค่าไม่ขึ้น | ต้อง Login ก่อน (liff.login) |
| ไม่มีปุ่ม Send Message บน Desktop | ปกติ — ฟังก์ชันนี้ใช้ได้เฉพาะใน LINE App |
| เพิ่ม scope แล้วลูกค้าไม่เห็นข้อมูลใหม่ | ลูกค้าต้อง consent ใหม่ |
| กดสร้าง Mini App ไม่ได้ | ต้องขอสิทธิ์ก่อนทางอีเมล dl_api_th@linecop.com |

## Pro Tips from Instructor

1. StackBlitz ดีมากสำหรับทดสอบ — ไม่ต้องติดตั้งอะไร เขียนโค้ดแล้ว preview ได้ทันที
2. Mini App + LINE OA ต้องอยู่ Provider เดียวกัน — วางแผนก่อนสร้าง
3. ใช้ liff.isInClient() เช็คว่าเปิดจากใน LINE หรือ Browser → แสดง UI ต่างกัน
4. Shortcut to Home Screen ทำให้ลูกค้าเข้า Mini App ง่ายมาก — เหมือนมีแอปบนมือถือ
5. Service Message ของ LINE Mini App Notice บล็อกไม่ได้ — ทรงพลังมากสำหรับการแจ้งเตือน
6. ในอนาคต LIFF จะค่อยๆ convert มาเป็น Mini App — ควรเริ่มเรียนรู้ตั้งแต่ตอนนี้
