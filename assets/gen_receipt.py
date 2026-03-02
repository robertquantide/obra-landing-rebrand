#!/usr/bin/env python3
"""Generate a realistic-looking contractor receipt image with a hand holding it."""

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import random
import math
import os

def create_receipt_image(output_path):
    """Create a realistic receipt held by a hand."""
    
    # Canvas size
    W, H = 800, 900
    
    # Create main image with white background
    img = Image.new('RGBA', (W, H), (248, 248, 248, 255))
    draw = ImageDraw.Draw(img)
    
    # --- Draw the hand (simplified but realistic silhouette) ---
    # Skin tone - slightly tanned/weathered
    skin = (210, 175, 140, 255)
    skin_shadow = (185, 150, 118, 255)
    skin_highlight = (225, 195, 165, 255)
    
    # Draw palm area (bottom portion)
    # Main palm
    draw.rounded_rectangle(
        [180, 550, 620, 900],
        radius=40,
        fill=skin
    )
    
    # Thumb (left side, gripping receipt)
    thumb_points = [
        (180, 600), (150, 550), (135, 480), (140, 430),
        (155, 400), (175, 390), (195, 400), (205, 450),
        (200, 550), (180, 600)
    ]
    draw.polygon(thumb_points, fill=skin)
    
    # Thumb shadow/detail
    draw.line([(160, 480), (170, 440), (180, 420)], fill=skin_shadow, width=3)
    
    # Fingers curling over top of receipt
    # Index finger
    finger_points = [
        (250, 200), (240, 170), (245, 140), (260, 120),
        (280, 115), (300, 125), (305, 150), (300, 200)
    ]
    draw.polygon(finger_points, fill=skin)
    draw.line([(265, 160), (285, 155)], fill=skin_shadow, width=2)
    
    # Middle finger  
    finger2_points = [
        (320, 190), (310, 155), (315, 120), (330, 100),
        (350, 95), (370, 105), (375, 135), (370, 190)
    ]
    draw.polygon(finger2_points, fill=skin)
    draw.line([(335, 140), (355, 135)], fill=skin_shadow, width=2)
    
    # Ring finger
    finger3_points = [
        (390, 200), (385, 165), (390, 130), (405, 115),
        (425, 112), (440, 122), (443, 150), (435, 200)
    ]
    draw.polygon(finger3_points, fill=skin)
    draw.line([(405, 145), (425, 142)], fill=skin_shadow, width=2)
    
    # Pinky finger (shorter)
    finger4_points = [
        (455, 220), (452, 190), (457, 165), (468, 150),
        (483, 148), (495, 155), (498, 180), (490, 220)
    ]
    draw.polygon(finger4_points, fill=skin)
    
    # Knuckle lines across top of hand
    for y_offset in [250, 255]:
        for x in range(260, 500, 10):
            variation = random.randint(-1, 1)
            draw.point((x, y_offset + variation), fill=skin_shadow)
    
    # Wrist crease lines
    for y in [570, 575, 580]:
        draw.line([(220 + random.randint(0,20), y), (580 + random.randint(-20,0), y)], 
                  fill=skin_shadow, width=1)
    
    # --- Draw the receipt paper ---
    # Receipt dimensions - slightly rotated/crumpled look
    receipt_x, receipt_y = 210, 180
    receipt_w, receipt_h = 380, 500
    
    # Receipt background (slightly off-white, like thermal paper)
    receipt_color = (252, 250, 245, 255)
    
    # Draw receipt with slight perspective (parallelogram)
    receipt_points = [
        (receipt_x + 5, receipt_y),           # top-left (slight offset)
        (receipt_x + receipt_w, receipt_y + 8), # top-right
        (receipt_x + receipt_w - 5, receipt_y + receipt_h),  # bottom-right
        (receipt_x, receipt_y + receipt_h - 5)  # bottom-left
    ]
    draw.polygon(receipt_points, fill=receipt_color, outline=(220, 218, 210))
    
    # Add subtle crumple effect - shadow lines
    for _ in range(8):
        sx = random.randint(receipt_x + 20, receipt_x + receipt_w - 20)
        sy = random.randint(receipt_y + 20, receipt_y + receipt_h - 20)
        length = random.randint(30, 80)
        angle = random.uniform(-0.3, 0.3)
        ex = sx + int(length * math.cos(angle))
        ey = sy + int(length * math.sin(angle))
        draw.line([(sx, sy), (ex, ey)], fill=(240, 238, 232, 100), width=1)
    
    # --- Receipt content ---
    # Try to load a monospace font, fall back to default
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 22)
        font_med = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 16)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 13)
    except:
        try:
            font_large = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf", 22)
            font_med = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf", 16)
            font_small = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf", 13)
        except:
            font_large = ImageFont.load_default()
            font_med = ImageFont.load_default()
            font_small = ImageFont.load_default()
    
    text_color = (40, 40, 40)
    light_text = (100, 100, 100)
    
    cx = receipt_x + 30  # content x start
    cy = receipt_y + 25  # content y start
    
    # Store header
    draw.text((cx + 60, cy), "THE HOME DEPOT", fill=text_color, font=font_large)
    cy += 30
    draw.text((cx + 40, cy), "Store #4721  Austin, TX", fill=light_text, font=font_small)
    cy += 18
    draw.text((cx + 45, cy), "(512) 555-0147", fill=light_text, font=font_small)
    cy += 18
    draw.text((cx + 20, cy), "02/27/2026  14:32  REG 07", fill=light_text, font=font_small)
    cy += 25
    
    # Separator
    draw.text((cx, cy), "=" * 32, fill=light_text, font=font_small)
    cy += 20
    
    # Line items
    items = [
        ("2x4x8 STUD GRADE    x6", "$4.28", "$25.68"),
        ("SIMPSON A35 TIES  x24", "$1.12", "$26.88"),
        ("QUIKRETE 80LB      x8", "$6.47", "$51.76"),
        ("3\" DECK SCREWS 5LB", "", "$18.97"),
        ("DEWALT BLADE 7-1/4\"", "", "$12.48"),
        ("TITEBOND III 16oz", "", "$8.97"),
        ("R-13 INSULATION ROLL", "", "$42.98"),
        ("ROMEX 12/2 250FT", "", "$89.47"),
        ("COPPER 1/2\" x10FT", "", "$18.76"),
        ("PVC CEMENT 8oz", "", "$6.87"),
    ]
    
    for desc, unit, total in items:
        draw.text((cx, cy), desc, fill=text_color, font=font_small)
        cy += 16
        if unit:
            draw.text((cx + 20, cy), f"@ {unit}", fill=light_text, font=font_small)
        draw.text((cx + 240, cy), total, fill=text_color, font=font_small)
        cy += 18
    
    # Separator
    cy += 5
    draw.text((cx, cy), "-" * 32, fill=light_text, font=font_small)
    cy += 20
    
    # Subtotal
    draw.text((cx, cy), "SUBTOTAL", fill=text_color, font=font_med)
    draw.text((cx + 220, cy), "$302.82", fill=text_color, font=font_med)
    cy += 22
    
    # Tax
    draw.text((cx, cy), "TAX  8.25%", fill=light_text, font=font_small)
    draw.text((cx + 235, cy), "$24.98", fill=light_text, font=font_small)
    cy += 22
    
    # Total
    draw.text((cx, cy), "═" * 32, fill=text_color, font=font_small)
    cy += 5
    draw.text((cx, cy), "TOTAL", fill=text_color, font=font_large)
    draw.text((cx + 195, cy), "$347.82", fill=text_color, font=font_large)
    cy += 30
    
    # Payment
    draw.text((cx, cy), "VISA ****4787", fill=light_text, font=font_small)
    cy += 16
    draw.text((cx, cy), "AUTH: 847291", fill=light_text, font=font_small)
    
    # --- Add subtle shadow under fingers ---
    shadow_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow_layer)
    
    # Shadow under curled fingers at top of receipt
    for i in range(15):
        alpha = max(0, 40 - i * 3)
        y = 195 + i
        shadow_draw.line([(240, y), (510, y)], fill=(0, 0, 0, alpha), width=1)
    
    # Shadow from thumb on left
    for i in range(10):
        alpha = max(0, 30 - i * 3)
        x = 200 + i
        shadow_draw.line([(x, 400), (x, 580)], fill=(0, 0, 0, alpha), width=1)
    
    img = Image.alpha_composite(img, shadow_layer)
    
    # --- Add slight paper texture ---
    # Random noise for paper texture
    noise_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    noise_draw = ImageDraw.Draw(noise_layer)
    for _ in range(2000):
        x = random.randint(receipt_x, receipt_x + receipt_w)
        y = random.randint(receipt_y, receipt_y + receipt_h)
        v = random.randint(0, 15)
        noise_draw.point((x, y), fill=(v, v, v, 20))
    
    img = Image.alpha_composite(img, noise_layer)
    
    # --- Slight vignette/depth effect ---
    # Convert to RGB for final output
    final = img.convert('RGB')
    
    # Apply very subtle blur to the hand areas only (not receipt text)
    # This gives depth of field effect
    
    # Save
    final.save(output_path, 'PNG', quality=95)
    file_size = os.path.getsize(output_path)
    print(f"Image saved: {output_path} ({file_size:,} bytes / {file_size/1024:.1f} KB)")
    return output_path

if __name__ == "__main__":
    output = "/home/ubuntu/.openclaw/workspace/projects/obra-landing/assets/contractor-receipt.png"
    create_receipt_image(output)
