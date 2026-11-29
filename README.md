# 🎬 SnapCode FX - Android Mobile App
**Smart QR Video Templates & Hyperlocal Freelance Editor Marketplace**  
*Created & Developed by Sunil • Built with Python & Flet (Flutter Core)*

---

## 🌟 Pitch Deck Ke Mutabiq Key Features (Pillars)

### 1. ⚡ Pillar 01: Smart QR Template & Tutorial Engine (DIY Mode)
- **Instant Import**: CapCut aur VN App presets ke direct 1-tap QR codes aur deep links.
- **30-Second Guides**: Har effect ke liye short step-by-step tutorial preview.
- **Trending Categories**: Glow FX, Velocity, Beat Sync, Color Grading, 3D Transitions, Anime Aura.
- **Custom QR Generator**: Creators apna CapCut / VN template link daal kar instant SnapCode QR generate kar sakte hain.

### 2. 📍 Pillar 02: Hyperlocal Radar Map & Editor Finder (Done-For-You Mode)
- **2 km – 10 km Radius Search**: Python `geopy` library se exact geodesic distance calculation.
- **Interactive Radar Map**: Visual radar view with live pins, ratings, rates, and verified badges.
- **Social Proof**: Instagram live followers & viral reels link, YouTube portfolio link.
- **Fixed Transparent Rate Cards**: ₹200/Reel, ₹500/Cinematic, ₹1200/Commercial.

### 3. 🛡️ Pillar 03: Frictionless Checkout & Escrow Payment Safety
- **Direct UPI Intent**: Google Pay, PhonePe, Paytm, aur BHIM intent options.
- **100% Escrow Protection**: Payment safe wallet me hold rehta hai aur final video approval ke baad hi editor ko release hota hai.

### 4. 🪙 Pillar 04: Gamified Coins & Referral Economy
- **50 Coins / Daily Login** claim karne ki suvidha.
- **100 Coins = ₹10 Direct Discount** custom video order par.
- **500 Coins / Friend Referral** code share karne par.

---

## 🛠️ Technical Stack (Page 9 of Pitch Deck)

| System Layer | Technology / Library | Core Role in APK |
| :--- | :--- | :--- |
| **Frontend UI Engine** | **Python Flet (Flutter Core)** | Native Android APK rendering & Dark UI |
| **Geolocation & Map** | **Geopy & OpenStreetMap** | 2–10 km nearby editor radius calculation |
| **QR & Media Assets** | **Python QRCode & Pillow** | Dynamic template QR generation & deep links |
| **Payments & Auth** | **UPI Intent & Escrow State** | 1-Tap Google login & Escrow safety wallet |

---

## 🚀 How to Run & Test the App

### 1. Run as Mobile App on PC
```bash
cd "C:\Users\ADMIN\.gemini\antigravity\scratch\snapcode_fx"
python main.py
```
*Yeh Flet window ko mobile screen aspect ratio (420x840) me launch karega.*

### 2. Live Test on Your Android Phone (Via Wi-Fi / Hotspot)
```bash
python run_mobile_web.py
```
- Terminal me aapka local IP dikhega (jaise `http://192.168.1.X:8550`).
- Apne Android phone ke browser (Chrome) me yeh link open karein.
- Aap **"Add to Home Screen"** karke ise apne phone me native app (PWA/WebAPK) ki tarah use kar sakte hain!

---

## 📦 How to Build the Android APK (`.apk` File)

### Method A: Cloud 1-Click Build (GitHub Actions - Recommended)
Is repository me `.github/workflows/build_apk.yml` pre-configured hai:
1. Is folder ko GitHub repository par push karein:
   ```bash
   git init
   git add .
   git commit -m "SnapCode FX Initial Commit"
   git remote add origin https://github.com/YOUR_USERNAME/snapcode_fx.git
   git push -u origin main
   ```
2. GitHub ke **Actions** tab me `Build SnapCode FX Android APK` automatically run hoga.
3. 3-5 minutes me **Artifacts** section se `SnapCode-FX-Android-APK.zip` download karke phone me install karein!

### Method B: Local Build with Flet CLI
Agar aapke system par Flutter aur Android SDK installed hai:
```bash
flet build apk --project snapcode_fx --product "SnapCode FX" --org com.sunil.snapcodefx
```
Build complete hone ke baad APK file `build/apk/` directory me generate hogi.

---

## 📂 Project Structure
```
snapcode_fx/
├── main.py                     # Main Flet Mobile UI with all 4 screens & navigation
├── qr_engine.py                # Python QRCode & Pillow dynamic generator
├── geo_radar.py                # Geopy distance & 2-10 km radius engine
├── data.py                     # Curated templates, editors, portfolios & economy
├── run_mobile_web.py           # Mobile web & local LAN server for live Android testing
├── pyproject.toml              # Flet Android package & permissions configuration
├── requirements.txt            # Python dependencies
├── .github/
│   └── workflows/
│       └── build_apk.yml       # Automated cloud APK build workflow
└── README.md                   # Full documentation
```
