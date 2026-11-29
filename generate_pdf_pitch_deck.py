"""
SnapCode FX - Presentation Pitch Deck PDF Generator
Generates a 12-slide, 16:9 widescreen presentation pitch deck PDF.
Designed matching the SnapCode FX competition deck.
"""

import os
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

PDF_FILENAME = "SnapCode_FX_Pitch_Deck.pdf"
SLIDE_WIDTH = 960  # 16:9 aspect ratio
SLIDE_HEIGHT = 540

# Color Palette
BG_DARK = HexColor("#0B0F19")
CARD_BG = HexColor("#161F30")
CARD_BORDER = HexColor("#1E293B")
CARD_BORDER_ACTIVE = HexColor("#334155")
TEXT_WHITE = HexColor("#FFFFFF")
TEXT_LIGHT = HexColor("#F8FAFC")
TEXT_MUTED = HexColor("#94A3B8")
TEXT_DIM = HexColor("#64748B")
ACCENT_PURPLE = HexColor("#8B5CF6")
ACCENT_CYAN = HexColor("#06B6D4")
ACCENT_AMBER = HexColor("#F59E0B")
ACCENT_GREEN = HexColor("#10B981")
ACCENT_PINK = HexColor("#EC4899")

def draw_slide_background(c, slide_num, total_slides=12):
    """Draws deep space dark background, top accent bar, and footer slide counter."""
    c.setFillColor(BG_DARK)
    c.rect(0, 0, SLIDE_WIDTH, SLIDE_HEIGHT, fill=1, stroke=0)
    
    # Top subtle purple-cyan glow strip
    c.setFillColor(ACCENT_PURPLE)
    c.rect(0, SLIDE_HEIGHT - 4, SLIDE_WIDTH * 0.6, 4, fill=1, stroke=0)
    c.setFillColor(ACCENT_CYAN)
    c.rect(SLIDE_WIDTH * 0.6, SLIDE_HEIGHT - 4, SLIDE_WIDTH * 0.4, 4, fill=1, stroke=0)

    # Footer
    if slide_num > 1:
        c.setFont("Helvetica", 9)
        c.setFillColor(TEXT_DIM)
        c.drawString(60, 25, "SnapCode FX • Created & Developed by Sunil")
        c.drawRightString(SLIDE_WIDTH - 60, 25, f"{slide_num:02d} / {total_slides:02d}")

def draw_header(c, category, title):
    """Draws consistent presentation header."""
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(ACCENT_PURPLE)
    c.drawString(60, SLIDE_HEIGHT - 65, category.upper())
    
    c.setFont("Helvetica-Bold", 26)
    c.setFillColor(TEXT_LIGHT)
    c.drawString(60, SLIDE_HEIGHT - 100, title)

def draw_card(c, x, y, w, h, border_color=CARD_BORDER):
    """Draws rounded modern UI card."""
    c.setFillColor(CARD_BG)
    c.setStrokeColor(border_color)
    c.setLineWidth(1)
    c.roundRect(x, y, w, h, 10, fill=1, stroke=1)

# =========================================================================
# SLIDE BUILDERS
# =========================================================================

def slide_1_cover(c):
    draw_slide_background(c, 1)
    
    # Subtle geometric decorative grid lines
    c.setStrokeColor(HexColor("#121927"))
    c.setLineWidth(1)
    c.line(0, 380, SLIDE_WIDTH, 380)
    c.line(0, 160, SLIDE_WIDTH, 160)
    c.line(320, 0, 320, SLIDE_HEIGHT)
    c.line(640, 0, 640, SLIDE_HEIGHT)
    
    # Category Pill
    c.setFillColor(HexColor("#2E1065"))
    c.roundRect(60, 370, 410, 28, 6, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(HexColor("#C084FC"))
    c.drawString(75, 379, "COMPETITION PITCH DECK  •  MOBILE APK & WEB INNOVATION")
    
    # Title
    c.setFont("Helvetica-Bold", 56)
    c.setFillColor(TEXT_WHITE)
    c.drawString(60, 290, "SnapCode FX")
    
    # Tagline
    c.setFont("Helvetica", 20)
    c.setFillColor(ACCENT_CYAN)
    c.drawString(60, 245, "Smart QR Video Templates & Hyperlocal Freelance Editor Marketplace")
    
    # Neon Accent underline
    c.setFillColor(ACCENT_PURPLE)
    c.rect(60, 220, 140, 4, fill=1, stroke=0)
    
    # Metadata footer
    c.setFont("Helvetica", 14)
    c.setFillColor(TEXT_MUTED)
    c.drawString(60, 150, "Creating, Sharing, and Hiring — All in One Code.")
    
    c.setFont("Helvetica-Bold", 13)
    c.setFillColor(TEXT_LIGHT)
    c.drawString(60, 110, "Created & Developed by ")
    c.setFillColor(ACCENT_AMBER)
    c.drawString(215, 110, "Sunil")
    c.setFillColor(TEXT_MUTED)
    c.drawString(255, 110, "•  Built with Python & Flet (Flutter Core)")

def slide_2_challenge(c):
    draw_slide_background(c, 2)
    draw_header(c, "01 • The Challenge", "Creators & Clients Ki 3 Badi Samasyaein")
    
    cards_data = [
        ("⏳", "Complex Editing", "Trending VFX seekhne me", "zyada samay aur steep", "learning curve lagta hai.", ACCENT_PURPLE),
        ("🎯", "No Local Discovery", "Aas-paas bharosemand", "aur verified video editors", "dhundna mushkil hota hai.", ACCENT_CYAN),
        ("👁️", "Zero Transparency", "Ghosting, delay aur clear", "rate card aur live", "portfolio proof ki kami.", ACCENT_AMBER),
    ]
    
    card_w = 266
    card_h = 320
    start_x = 60
    start_y = 120
    
    for i, (icon, title, l1, l2, l3, accent) in enumerate(cards_data):
        x = start_x + i * (card_w + 20)
        draw_card(c, x, start_y, card_w, card_h)
        
        # Icon Pill
        c.setFillColor(HexColor("#0B0F19"))
        c.roundRect(x + 20, start_y + card_h - 70, 50, 50, 10, fill=1, stroke=0)
        c.setFont("Helvetica", 22)
        c.drawString(x + 32, start_y + card_h - 56, icon)
        
        # Title
        c.setFont("Helvetica-Bold", 18)
        c.setFillColor(TEXT_LIGHT)
        c.drawString(x + 20, start_y + card_h - 110, title)
        
        # Underline accent
        c.setFillColor(accent)
        c.rect(x + 20, start_y + card_h - 122, 40, 3, fill=1, stroke=0)
        
        # Desc lines
        c.setFont("Helvetica", 14)
        c.setFillColor(TEXT_MUTED)
        c.drawString(x + 20, start_y + card_h - 160, l1)
        c.drawString(x + 20, start_y + card_h - 185, l2)
        c.drawString(x + 20, start_y + card_h - 210, l3)

def slide_3_solution(c):
    draw_slide_background(c, 3)
    draw_header(c, "02 • The Solution", "SnapCode FX: Ek App, Do Solutions")
    
    solutions = [
        ("DIY Instant Templates", "1-Tap CapCut & VN QR codes aur 30-second step-by-step video guides.", ACCENT_PURPLE, "Pillar 01"),
        ("Done-For-You Marketplace", "Nearby verified freelance editors ko radar map se hire karne ki suvidha.", ACCENT_CYAN, "Pillar 02"),
        ("Gamified Wallet & Economy", "Daily login coins aur referrals se direct editing orders par instant discount.", ACCENT_AMBER, "Pillar 03"),
    ]
    
    start_y = 310
    for title, desc, col, badge in solutions:
        draw_card(c, 60, start_y, 840, 80)
        
        # Pill badge
        c.setFillColor(HexColor("#0B0F19"))
        c.roundRect(80, start_y + 42, 90, 24, 4, fill=1, stroke=0)
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(col)
        c.drawString(98, start_y + 49, badge)
        
        # Title
        c.setFont("Helvetica-Bold", 17)
        c.setFillColor(TEXT_LIGHT)
        c.drawString(185, start_y + 46, title)
        
        # Desc
        c.setFont("Helvetica", 13)
        c.setFillColor(TEXT_MUTED)
        c.drawString(80, start_y + 18, desc)
        
        start_y -= 100

def slide_4_pillar_1(c):
    draw_slide_background(c, 4)
    draw_header(c, "03 • Pillar 01", "Smart QR Template & Tutorial Engine")
    
    # Left visual container
    draw_card(c, 60, 100, 380, 340)
    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(ACCENT_PURPLE)
    c.drawString(90, 395, "🎬 Instant Preset Scanner")
    c.setFont("Helvetica", 12)
    c.setFillColor(TEXT_MUTED)
    c.drawString(90, 370, "Camera ya scanner point karke 1-tap me preset load.")
    
    # Mock visual preview box
    c.setFillColor(HexColor("#0B0F19"))
    c.roundRect(90, 140, 320, 200, 8, fill=1, stroke=0)
    c.setFillColor(TEXT_DIM)
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(250, 245, "[ CapCut & VN QR Code Engine ]")
    c.setFont("Helvetica", 11)
    c.drawCentredString(250, 220, "Dynamic Pillow & QRCode Base64 Generator")
    c.setFillColor(ACCENT_GREEN)
    c.drawCentredString(250, 180, "● Deep Link Ready: snapcodefx.app/preset")
    
    # Right feature cards
    features = [
        ("Instant Import", "CapCut aur VN App presets ke direct 1-tap scannable QR codes."),
        ("30-Sec Guides", "Har effect ke liye short, clear step-by-step visual workflow tutorial."),
        ("Trending Categories", "Glow FX, Velocity, Beat Sync, Kodak Gold LUTs, 3D Transitions."),
        ("Zero Learning Curve", "Beginners ke liye raw clip daalo aur 1-click viral output ready."),
    ]
    
    fy = 360
    for t, d in features:
        c.setFillColor(ACCENT_PURPLE)
        c.circle(480, fy + 7, 5, fill=1, stroke=0)
        c.setFont("Helvetica-Bold", 15)
        c.setFillColor(TEXT_LIGHT)
        c.drawString(500, fy, t)
        c.setFont("Helvetica", 12)
        c.setFillColor(TEXT_MUTED)
        c.drawString(500, fy - 18, d)
        fy -= 70

def slide_5_pillar_2(c):
    draw_slide_background(c, 5)
    draw_header(c, "04 • Pillar 02", "Hyperlocal Radar Map & Editor Finder")
    
    draw_card(c, 60, 100, 420, 340)
    
    items = [
        ("2 km – 10 km Radius Search", "Python Geopy library se exact geodesic distance calculate hoti hai.", ACCENT_CYAN),
        ("Live Interactive Map Pins", "Nearby verified editors ke live ratings, reviews, aur rate cards.", ACCENT_AMBER),
        ("Custom Order Upload", "Raw video clips attach karke direct custom editing request bhejein.", ACCENT_GREEN),
    ]
    
    iy = 360
    for title, desc, col in items:
        c.setFillColor(col)
        c.rect(90, iy + 6, 4, 30, fill=1, stroke=0)
        c.setFont("Helvetica-Bold", 16)
        c.setFillColor(TEXT_LIGHT)
        c.drawString(105, iy + 16, title)
        c.setFont("Helvetica", 12)
        c.setFillColor(TEXT_MUTED)
        c.drawString(105, iy - 4, desc)
        iy -= 90
        
    # Right Radar graphic simulation
    draw_card(c, 510, 100, 390, 340)
    c.setFont("Helvetica-Bold", 15)
    c.setFillColor(ACCENT_CYAN)
    c.drawString(540, 395, "📡 Live Radar Scanner (Delhi CP Demo)")
    
    c.setFillColor(HexColor("#0B0F19"))
    c.roundRect(540, 130, 330, 240, 12, fill=1, stroke=0)
    
    # Radar rings
    cx, cy = 705, 250
    c.setStrokeColor(HexColor("#1E293B"))
    c.setLineWidth(1)
    c.circle(cx, cy, 90, fill=0, stroke=1)
    c.circle(cx, cy, 55, fill=0, stroke=1)
    c.circle(cx, cy, 25, fill=0, stroke=1)
    
    # Center pin (You)
    c.setFillColor(ACCENT_CYAN)
    c.circle(cx, cy, 6, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(cx - 18, cy - 18, "YOU (0 km)")
    
    # Nearby editor pins
    c.setFillColor(ACCENT_PURPLE)
    c.circle(cx + 35, cy + 30, 5, fill=1, stroke=0)
    c.drawString(cx + 44, cy + 28, "Sunil FX (1.2 km)")
    
    c.setFillColor(ACCENT_AMBER)
    c.circle(cx - 45, cy + 20, 5, fill=1, stroke=0)
    c.drawString(cx - 120, cy + 18, "Priya Sharma (2.8 km)")

def slide_6_trust(c):
    draw_slide_background(c, 6)
    draw_header(c, "05 • Trust & Transparency", "Social Proof & Clear Charges")
    
    grid = [
        ("📸 Instagram Portfolio", "Editor ke live viral reels, views aur authentic followers count verify karein.", ACCENT_PINK),
        ("▶️ YouTube Channel Link", "Long-form aur Shorts video editing samples ka transparent proof.", HexColor("#EF4444")),
        ("💰 Fixed Rate Cards", "₹200/Reel aur ₹500/Cinematic — zero hidden charges ya bargaining.", ACCENT_AMBER),
        ("🏷️ Skill Specialty Tags", "3D Animations, Velocity Sync, DaVinci Color Grading tags.", ACCENT_CYAN),
    ]
    
    positions = [(60, 250), (490, 250), (60, 110), (490, 110)]
    for (title, desc, col), (x, y) in zip(grid, positions):
        draw_card(c, x, y, 410, 115)
        c.setFont("Helvetica-Bold", 16)
        c.setFillColor(col)
        c.drawString(x + 20, y + 78, title)
        c.setFont("Helvetica", 12)
        c.setFillColor(TEXT_MUTED)
        c.drawString(x + 20, y + 46, desc[:45])
        c.drawString(x + 20, y + 26, desc[45:])

def slide_7_retention(c):
    draw_slide_background(c, 7)
    draw_header(c, "06 • User Retention", "Gamified Coins & Referral Economy")
    
    # 3 Big Stat Blocks
    stats = [
        ("50", "Coins / Daily Login", "Daily streak reward har roz app kholne par.", ACCENT_PURPLE),
        ("100 = ₹10", "Direct Discount Rate", "Instant cash discount video booking par.", ACCENT_AMBER),
        ("500", "Coins / Friend Referral", "Apne referral code se doston ko invite karein.", ACCENT_GREEN),
    ]
    
    start_x = 60
    w = 266
    for i, (num, label, desc, col) in enumerate(stats):
        x = start_x + i * (w + 20)
        draw_card(c, x, 170, w, 240)
        
        c.setFont("Helvetica-Bold", 34)
        c.setFillColor(col)
        c.drawCentredString(x + w / 2, 335, num)
        
        c.setFont("Helvetica-Bold", 14)
        c.setFillColor(TEXT_LIGHT)
        c.drawCentredString(x + w / 2, 290, label)
        
        c.setFont("Helvetica", 11)
        c.setFillColor(TEXT_MUTED)
        c.drawCentredString(x + w / 2, 240, desc)
        
    # Bottom explainer banner
    draw_card(c, 60, 90, 840, 55)
    c.setFont("Helvetica-Bold", 13)
    c.setFillColor(TEXT_LIGHT)
    c.drawCentredString(480, 110, "Earned coins ko custom editing hiring aur premium templates par instant discount ke liye redeem karein.")

def slide_8_checkout(c):
    draw_slide_background(c, 8)
    draw_header(c, "07 • Frictionless Checkout", "1-Tap Login & Escrow Payment Safety")
    
    steps = [
        ("⚡ 2-Second Login", "Google 1-Tap, Phone OTP, aur Guest Mode authentication."),
        ("📱 Direct UPI Intent", "GPay, PhonePe, Paytm, aur BHIM par 1-tap instant payment redirect."),
        ("🛡️ 100% Escrow Protection", "Payment safe wallet me lock rehta hai; final video delivery approval ke baad hi editor ko release hota hai."),
    ]
    
    start_x = 60
    w = 266
    for i, (title, desc) in enumerate(steps):
        x = start_x + i * (w + 20)
        draw_card(c, x, 130, w, 280)
        
        c.setFont("Helvetica-Bold", 18)
        c.setFillColor(TEXT_LIGHT)
        c.drawString(x + 20, 360, title)
        
        c.setFont("Helvetica", 12)
        c.setFillColor(TEXT_MUTED)
        words = desc.split()
        line = ""
        ly = 310
        for wd in words:
            if len(line + " " + wd) < 28:
                line += " " + wd
            else:
                c.drawString(x + 20, ly, line.strip())
                line = wd
                ly -= 22
        if line:
            c.drawString(x + 20, ly, line.strip())

def slide_9_tech_stack(c):
    draw_slide_background(c, 9)
    draw_header(c, "08 • Engineering & Architecture", "SnapCode FX APK Technical Stack")
    
    # Table Header
    draw_card(c, 60, 100, 840, 310)
    
    c.setFillColor(HexColor("#0B0F19"))
    c.roundRect(80, 350, 800, 40, 6, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(TEXT_MUTED)
    c.drawString(100, 365, "SYSTEM LAYER")
    c.drawString(320, 365, "TECHNOLOGY / LIBRARY")
    c.drawString(560, 365, "CORE ROLE IN APK")
    
    rows = [
        ("Frontend UI Engine", "Python Flet (Flutter Core)", "Native Android APK rendering & Dark UI", ACCENT_PURPLE),
        ("Geolocation & Radar", "Geopy & OpenStreetMap", "2–10 km nearby editor radius distance math", ACCENT_CYAN),
        ("QR & Media Assets", "Python QRCode & Pillow", "Dynamic template QR generation & deep links", ACCENT_AMBER),
        ("Payments & Auth", "UPI Intent & Escrow State", "1-Tap Google login & Escrow protection wallet", ACCENT_GREEN),
    ]
    
    ry = 300
    for layer, tech, role, col in rows:
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(col)
        c.drawString(100, ry, layer)
        
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(TEXT_LIGHT)
        c.drawString(320, ry, tech)
        
        c.setFont("Helvetica", 11)
        c.setFillColor(TEXT_MUTED)
        c.drawString(560, ry, role)
        
        c.setStrokeColor(HexColor("#1E293B"))
        c.setLineWidth(1)
        c.line(80, ry - 14, 880, ry - 14)
        ry -= 50

def slide_10_journey(c):
    draw_slide_background(c, 10)
    draw_header(c, "09 • User Workflow", "End-to-End APK User Journey")
    
    steps = [
        ("1", "1-Tap Login", "Google sign-in & 50 daily coins claimed automatically."),
        ("2", "Choose Mode", "QR template scan (DIY) ya local editor search."),
        ("3", "Verify & Book", "Insta portfolio check & coin discount apply."),
        ("4", "Safe Delivery", "UPI Escrow payment & final reel approval release."),
    ]
    
    start_x = 60
    w = 195
    for i, (num, step_title, step_desc) in enumerate(steps):
        x = start_x + i * (w + 20)
        draw_card(c, x, 140, w, 260)
        
        # Step Number Badge
        c.setFillColor(ACCENT_PURPLE if i < 3 else ACCENT_GREEN)
        c.circle(x + w / 2, 345, 20, fill=1, stroke=0)
        c.setFont("Helvetica-Bold", 16)
        c.setFillColor(TEXT_WHITE)
        c.drawCentredString(x + w / 2, 339, num)
        
        c.setFont("Helvetica-Bold", 15)
        c.setFillColor(TEXT_LIGHT)
        c.drawCentredString(x + w / 2, 290, step_title)
        
        c.setFont("Helvetica", 11)
        c.setFillColor(TEXT_MUTED)
        words = step_desc.split()
        line = ""
        ly = 240
        for wd in words:
            if len(line + " " + wd) < 22:
                line += " " + wd
            else:
                c.drawCentredString(x + w / 2, ly, line.strip())
                line = wd
                ly -= 18
        if line:
            c.drawCentredString(x + w / 2, ly, line.strip())

def slide_11_future(c):
    draw_slide_background(c, 11)
    draw_header(c, "10 • Market Impact & Scale", "Ecosystem Value & Future Scope")
    
    # Left Box
    draw_card(c, 60, 110, 410, 300)
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(ACCENT_CYAN)
    c.drawString(90, 365, "Dual-Sided Impact")
    
    points_left = [
        ("Creators:", "Zero-effort viral edits aur affordable local hiring."),
        ("Local Editors:", "Hyperlocal clients aur instant monetization."),
        ("Businesses:", "Fast daily social media video production on budget."),
    ]
    ly = 320
    for k, v in points_left:
        c.setFont("Helvetica-Bold", 13)
        c.setFillColor(TEXT_LIGHT)
        c.drawString(90, ly, k)
        c.setFont("Helvetica", 11)
        c.setFillColor(TEXT_MUTED)
        c.drawString(90, ly - 18, v)
        ly -= 55
        
    # Right Box
    draw_card(c, 490, 110, 410, 300)
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(ACCENT_AMBER)
    c.drawString(520, 365, "Next-Gen Roadmap")
    
    points_right = [
        ("AI Auto-Beat Sync:", "Automatic raw clip cutting engine."),
        ("Encrypted Chat:", "Client aur editor ke beech direct messaging."),
        ("Creator Fund:", "Top template makers ke liye monthly rewards."),
    ]
    ry = 320
    for k, v in points_right:
        c.setFont("Helvetica-Bold", 13)
        c.setFillColor(TEXT_LIGHT)
        c.drawString(520, ry, k)
        c.setFont("Helvetica", 11)
        c.setFillColor(TEXT_MUTED)
        c.drawString(520, ry - 18, v)
        ry -= 55

def slide_12_closing(c):
    draw_slide_background(c, 12)
    
    # Big Sparkle Icon / Badge
    c.setFont("Helvetica", 36)
    c.drawCentredString(480, 370, "✨")
    
    # Title
    c.setFont("Helvetica-Bold", 44)
    c.setFillColor(TEXT_WHITE)
    c.drawCentredString(480, 305, "SnapCode FX")
    
    # Tagline
    c.setFont("Helvetica", 18)
    c.setFillColor(ACCENT_CYAN)
    c.drawCentredString(480, 255, "Creating, Sharing, and Hiring — All in One Code.")
    
    # Neon Accent
    c.setFillColor(ACCENT_PURPLE)
    c.rect(480 - 80, 230, 160, 3, fill=1, stroke=0)
    
    # Call to action
    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(ACCENT_AMBER)
    c.drawCentredString(480, 160, "Thank You • Ready for Jury Q&A & Live APK Demo")
    
    c.setFont("Helvetica", 12)
    c.setFillColor(TEXT_MUTED)
    c.drawCentredString(480, 120, "Developed by Sunil • Built with Python & Flet (Flutter Core)")

def generate_pitch_deck_pdf(output_path):
    c = canvas.Canvas(output_path, pagesize=(SLIDE_WIDTH, SLIDE_HEIGHT))
    
    slides = [
        slide_1_cover,
        slide_2_challenge,
        slide_3_solution,
        slide_4_pillar_1,
        slide_5_pillar_2,
        slide_6_trust,
        slide_7_retention,
        slide_8_checkout,
        slide_9_tech_stack,
        slide_10_journey,
        slide_11_future,
        slide_12_closing,
    ]
    
    for i, slide_fn in enumerate(slides):
        slide_fn(c)
        c.showPage()
        
    c.save()
    print(f"Presentation deck successfully generated at: {output_path}")

if __name__ == "__main__":
    out = os.path.join(r"C:\Users\ADMIN\.gemini\antigravity\scratch\snapcode_fx", PDF_FILENAME)
    generate_pitch_deck_pdf(out)
