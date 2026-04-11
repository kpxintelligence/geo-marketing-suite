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
