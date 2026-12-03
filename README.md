# 🏫 School Attendance Automation Web App

Yeh ek poora aur surakshit School Attendance Automation Web App hai jo **Python Flask** aur **SQLite** par bana hai. Yeh mobile phones aur desktop dono par aasaani se chalta hai, aur isme **Hinglish** aur **Hindi** dono bhashaon ka sahara hai.

---

## 🌟 Mukhya Features

1. **Role-Based Login & Security**:
   - Pehli baar setup karne ke liye **Secret Setup Key** zaroori hai.
   - **Admin**: Teacher/Admin accounts banana, band/chalu karna, password reset karna, aur saare rights.
   - **Teacher**: Sirf apni assigned class dekhna aur sirf **aaj ki date** ki attendance lagana.
   - **Self-Service**: Har koi apna password badal sakta hai. Password badalne par sabhi purane logins turant band (terminate) ho jaate hain.
   - **Brute-force Lockout**: 5 baar galat password daalne par account 15 minute ke liye lock ho jaata hai.
   - **CSRF Protection**: Sabhi forms aur requests protected hain.

2. **Classes & Students Management**:
   - Class banana, badalna, aur archive karna. Record wali class delete nahi hogi (surakshit rahegi).
   - Single student form ya **CSV Bulk Upload** (`roll,name,phone`).
   - Students ko hatana (**Soft Delete**) aur zaroorat padne par **Wapas Laana (Restore)**.
   - **Class Promotion (Agli class mein bhejna)**: Batch promotion wizard jisme purana attendance record purani class ke sath hi surakshit rehta hai.

3. **Attendance System**:
   - **Present (P)**, **Absent (A)**, **Leave (L)** ke bade touch-friendly buttons.
   - **Pehle se kuch chuna na ho** (Koi galti se submit na ho).
   - **"Baaki sabko Present"** button jo bache hue students ko ek click mein Present karta hai.
   - **Date Lock**: Future date ki attendance nahi lag sakti. Teachers sirf aaj ki lagayein, Admin pichhli date bhi sudhaar sakta hai.
   - **Sunday Off & Holiday Calendar**: Chhutti wale din attendance marking lock rehti hai.

4. **Reports & Audit Trail**:
   - **Monthly Report**: Attendance percentage formula: $\text{Percentage} = \frac{P}{P + A + L} \times 100\%$ aur Excel ke liye UTF-8 CSV download.
   - **Kam Attendance Wali List (Defaulters)**: Admin dwara tay kiye gaye threshold (jaise 75%) se kam attendance wale bacchon ki list with WhatsApp contact.
   - **School-Wide Daily Report**: Aaj ke kul upasthit/anupasthit aur absent students ki poori soochi.
   - **Activity Record (Audit Trail)**: Kisne, kab, kya badla (full history).

5. **WhatsApp Meta Cloud API Integration**:
   - Settings page par API Token, Phone Number ID, aur App Secret save karein (Secrets dobara plain text mein nahi dikhenge).
   - Aaj attendance save hone par absent bacchon ke parents ko background queue se sandesh.
   - **Idempotency Guarantee**: Ek din mein ek student ko duplicate absent message kabhi nahi jayega.
   - **Sudhaar (Correction) Logic**:
     - Agar message queue mein hai aur status badal gaya, to cancel ho jayega.
     - Agar message ja chuka tha aur attendance sudhaari gayi, to naya Sudhaar sandesh jayega.
   - **Webhook & Signature Check**: Meta se aane wale delivery status (`sent`, `delivered`, `read`) HMAC-SHA256 signature se verify hote hain.

6. **Automated Backups**:
   - Rozana SQLite snapshot save hota hai (aakhri 14 backup files surakshit rehti hain).
   - Admin panel se sanitized backup download (jisme se WhatsApp secrets redact ho jaate hain).

---

## 🚀 1. Install & Run (Kaise Chalayein)

### Step 1: Clone ya Download Karein
Code ko apne folder mein rakhein:
```bash
cd c:\Users\User\Desktop\coaching
```

### Step 2: Requirements Install Karein
```bash
python -m pip install -r requirements.txt
```

### Step 3: Server Start Karein
**Development Mode:**
```bash
python run.py
```

**Production Mode (Waitress WSGI ke sath):**
```bash
python run.py --prod
```

Server chalne par terminal mein **Secret Setup Key** print hogi:
```text
============================================================
🏫 School Attendance Automation Web App (Flask + SQLite)
📍 Timezone: Asia/Kolkata (IST)
🔑 Secret Setup Key: 9f8e7d6c5b4a3210
🌐 Running on: http://127.0.0.1:5000
============================================================
```

### Step 4: First Time Admin Setup
1. Browser mein `http://127.0.0.1:5000` kholein.
2. App automatically `/setup` par le jayega.
3. Terminal se **Secret Setup Key** copy karke paste karein.
4. Apna Admin username aur password banayein.
5. Setup safal hone ke baad ab aap login kar sakte hain!

---

## 🔄 2. App Upgrade (Bina Data Khoye)

Aapka poora data `instance/school.db` SQLite file mein surakshit rehta hai. Jab bhi naya code update karein:
1. Purani `instance/` directory aur `backups/` directory ko waise hi rehne dein.
2. Naye code files copy karein.
3. `python -m pip install -r requirements.txt` chalayein.
4. Server restart karein. Data waise ka waisa surakshit rahega!

---

## 💾 3. Backup Wapas Laana (Database Restore)

Agar aapko purana backup wapas lana ho:
1. Server ko band karein (`Ctrl + C`).
2. `backups/` folder se apna desired snapshot file chunein (jaise `backup_2026-11-28_180000.sqlite`).
3. Use copy karke `instance/school.db` ke naam se replace kar dein:
   ```bash
   # Windows PowerShell example:
   Copy-Item "backups/backup_2026-11-28_180000.sqlite" "instance/school.db" -Force
   ```
4. Server restart karein. Poora purana data restore ho jayega!

---

## 💬 4. WhatsApp Meta Cloud API Setup

### A. Meta Developer Portal Setup
1. [Meta for Developers](https://developers.facebook.com/) par login karke **WhatsApp** app banayein.
2. API Setup section se apna **Phone Number ID** aur **WhatsApp Business Account ID** note karein.
3. Ek **Permanent System User Access Token** banayein jisme `whatsapp_business_messaging` permission ho.

### B. Approved Templates Banayein
Meta Business Manager mein 2 templates approve karwayein:

**Template 1: Absent Notice (`attendance_absent_alert`)**
- Category: `UTILITY`
- Language: Hindi (`hi`) ya English (`en`)
- Body Text Example:
  ```text
  Namaste, aapka baccha {{1}} aaj दिनांक {{2}} ko class {{3}} mein anupasthit (Absent) hai. Kripya dhyan dein. - School Admin
  ```
- Parameters: `{{1}}` = Student Name, `{{2}}` = Date, `{{3}}` = Class Name

**Template 2: Correction Notice (`attendance_correction_alert`)**
- Category: `UTILITY`
- Body Text Example:
  ```text
  Namaste, kripya dhyan dein, {{1}} ki attendance mein sudhaar kiya gaya hai. Wo aaj दिनांक {{2}} ko class {{3}} mein {{4}} hain. - School Admin
  ```
- Parameters: `{{1}}` = Student Name, `{{2}}` = Date, `{{3}}` = Class Name, `{{4}}` = Status

### C. App Settings Mein Bharein
1. Admin ban kar login karein aur **Settings** par jayein.
2. `WhatsApp Service Chalu Karein` check karein.
3. Access Token, Phone Number ID, Template names bharein aur Save karein.

### D. Webhook Configure Karein
Meta App Dashboard mein Webhook configure karein:
- **Callback URL**: `https://your-domain.com/api/whatsapp/webhook`
- **Verify Token**: Jo aapke Settings mein set hai (default: `school_verify_token_123`)
- **Webhook Fields**: `messages` subscribe karein taaki delivered/read receipt aati rahein.

---

## 🐳 5. Docker Deployment

Docker aur Docker Compose se ek command mein chalane ke liye:
```bash
docker compose up -d --build
```
Isme host folder ke `./instance` aur `./backups` bind-mounted hain, isliye container restart ya update hone par data kabhi gayab nahi hoga.
