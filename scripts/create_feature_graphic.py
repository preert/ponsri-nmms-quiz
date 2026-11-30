from PIL import Image, ImageDraw, ImageFont
import math

width = 1024
height = 500

# Create gradient background (deep indigo / royal navy)
img = Image.new("RGBA", (width, height), (0, 0, 0, 255))
draw = ImageDraw.Draw(img)

# Gradient background
for y in range(height):
    ratio = y / height
    r = int(24 + (30 - 24) * ratio)
    g = int(27 + (58 - 27) * ratio)
    b = int(75 + (138 - 75) * ratio)
    draw.line([(0, y), (width, y)], fill=(r, g, b, 255))

# Add subtle accent glow / circle in background
accent = Image.new("RGBA", (width, height), (0, 0, 0, 0))
adraw = ImageDraw.Draw(accent)
adraw.ellipse([width - 350, -100, width + 200, 450], fill=(79, 70, 229, 60))
adraw.ellipse([-100, height - 250, 300, height + 150], fill=(99, 102, 241, 45))
img = Image.alpha_composite(img, accent)
draw = ImageDraw.Draw(img)

# Place App Logo on left
logo = Image.open("logo.png").convert("RGBA")
logo_size = 280
logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

# Create rounded white container for logo
logo_bg_size = logo_size + 24
logo_bg = Image.new("RGBA", (logo_bg_size, logo_bg_size), (0,0,0,0))
lbg_draw = ImageDraw.Draw(logo_bg)
lbg_draw.rounded_rectangle([0, 0, logo_bg_size, logo_bg_size], radius=36, fill=(255, 255, 255, 255), outline=(224, 231, 255, 255), width=4)
logo_bg.paste(logo, (12, 12), logo)

# Paste logo container
logo_x = 70
logo_y = (height - logo_bg_size) // 2
img.paste(logo_bg, (logo_x, logo_y), logo_bg)

# Typography on the right
font_bold = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 38)
font_sub = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 20)
font_tag = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 16)
try:
    font_gu = ImageFont.truetype("/System/Library/Fonts/Supplemental/Gujarati Sangam MN.ttc", 22)
except:
    font_gu = font_sub

text_x = logo_x + logo_bg_size + 50

# Badge pill
pill_w = 260
pill_h = 34
pill_img = Image.new("RGBA", (pill_w, pill_h), (0, 0, 0, 0))
pdraw = ImageDraw.Draw(pill_img)
pdraw.rounded_rectangle([0, 0, pill_w, pill_h], radius=12, fill=(255, 255, 255, 30), outline=(255, 255, 255, 80), width=1)
pdraw.text((16, 8), "CET (Std 5) & NMMS (Std 8)", font=font_tag, fill=(224, 231, 255, 255))
img.paste(pill_img, (text_x, 105), pill_img)

# Main Title
draw.text((text_x, 155), "NMMS & CET Practice Tests", font=font_bold, fill=(255, 255, 255, 255))

# Subtitle (School Name)
draw.text((text_x, 215), "PM SHRI PRATHMIK VIDHYAMANDIR PONSRI", font=font_sub, fill=(216, 180, 254, 255))

# Gujarati subtitle
try:
    draw.text((text_x, 250), "પીએમ શ્રી પ્રાથમિક વિદ્યામંદિર પોંસરી", font=font_gu, fill=(199, 210, 254, 255))
except Exception as e:
    pass

# Feature highlight pills
features = ["✓ Mock Tests", "✓ Live Timer", "✓ Instant Results", "✓ Leaderboard"]
fx = text_x
fy = 320
for f in features:
    fw = int(draw.textlength(f, font=font_tag)) + 24
    f_img = Image.new("RGBA", (fw, 32), (0, 0, 0, 0))
    fdraw = ImageDraw.Draw(f_img)
    fdraw.rounded_rectangle([0, 0, fw, 32], radius=10, fill=(99, 102, 241, 70), outline=(129, 140, 248, 120), width=1)
    fdraw.text((12, 7), f, font=font_tag, fill=(255, 255, 255, 255))
    img.paste(f_img, (fx, fy), f_img)
    fx += fw + 12

# Save as 1024x500 RGB PNG
img = img.convert("RGB")
img.save("play_store_assets/feature_graphic_1024x500.png", "PNG", quality=95)
print("Feature graphic generated successfully: play_store_assets/feature_graphic_1024x500.png")
