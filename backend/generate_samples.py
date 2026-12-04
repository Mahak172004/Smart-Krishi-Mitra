"""
Generate synthetic sample crop leaf images for instant testing of AI Pest Classifier.
Creates:
1. healthy_leaf.jpg
2. tomato_early_blight.jpg
3. wheat_yellow_rust.jpg
4. soybean_yellow_mosaic.jpg
"""
import os
import random
from PIL import Image, ImageDraw, ImageFilter

def make_sample_images():
    output_dir = os.path.join(os.path.dirname(__file__), "..", "data", "sample_leaves")
    os.makedirs(output_dir, exist_ok=True)

    # 1. Healthy Leaf (Vibrant green, smooth texture)
    img_healthy = Image.new("RGB", (300, 300), (245, 245, 240))
    draw = ImageDraw.Draw(img_healthy)
    # Draw leaf contour
    draw.polygon([(150, 20), (250, 150), (150, 280), (50, 150)], fill=(45, 145, 50))
    # Leaf midrib & veins
    draw.line([(150, 20), (150, 280)], fill=(80, 185, 70), width=4)
    for y in range(60, 250, 30):
        draw.line([(150, y), (90, y - 15)], fill=(65, 170, 60), width=2)
        draw.line([(150, y), (210, y - 15)], fill=(65, 170, 60), width=2)
    img_healthy = img_healthy.filter(ImageFilter.GaussianBlur(1))
    img_healthy.save(os.path.join(output_dir, "healthy_leaf.jpg"), quality=95)

    # 2. Tomato Early Blight (Dark brown concentric rings, yellow halo)
    img_blight = Image.new("RGB", (300, 300), (245, 245, 240))
    draw = ImageDraw.Draw(img_blight)
    draw.polygon([(150, 20), (250, 150), (150, 280), (50, 150)], fill=(60, 120, 50))
    # Veins
    draw.line([(150, 20), (150, 280)], fill=(80, 140, 60), width=4)
    # Lesions with yellow halos and dark brown centers
    spots = [(120, 100, 30), (180, 140, 35), (130, 200, 28), (170, 220, 22)]
    for sx, sy, r in spots:
        # Yellow chlorotic halo
        draw.ellipse([sx - r - 8, sy - r - 8, sx + r + 8, sy + r + 8], fill=(195, 180, 45))
        # Concentric necrotic rings
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(110, 60, 25))
        draw.ellipse([sx - r + 6, sy - r + 6, sx + r - 6, sy + r - 6], fill=(75, 40, 15))
        draw.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(45, 25, 10))
    img_blight = img_blight.filter(ImageFilter.GaussianBlur(1))
    img_blight.save(os.path.join(output_dir, "tomato_early_blight.jpg"), quality=95)

    # 3. Wheat Yellow Rust (Elongated narrow leaf with yellow/orange stripes)
    img_rust = Image.new("RGB", (300, 300), (245, 245, 240))
    draw = ImageDraw.Draw(img_rust)
    # Elongated wheat leaf
    draw.polygon([(150, 10), (200, 150), (170, 290), (130, 290), (100, 150)], fill=(90, 155, 60))
    draw.line([(150, 10), (150, 290)], fill=(120, 180, 70), width=2)
    # Yellow rust pustule lines
    for x in [125, 140, 160, 175]:
        for y in range(40, 260, 12):
            draw.ellipse([x - 2, y - 4, x + 2, y + 4], fill=(235, 185, 20))
            if random.random() > 0.4:
                draw.ellipse([x - 1, y - 2, x + 1, y + 2], fill=(210, 140, 15))
    img_rust = img_rust.filter(ImageFilter.GaussianBlur(1))
    img_rust.save(os.path.join(output_dir, "wheat_yellow_rust.jpg"), quality=95)

    # 4. Soybean Yellow Mosaic (Irregular bright yellow mottling)
    img_mosaic = Image.new("RGB", (300, 300), (245, 245, 240))
    draw = ImageDraw.Draw(img_mosaic)
    draw.polygon([(150, 25), (255, 140), (150, 275), (45, 140)], fill=(75, 145, 55))
    # Yellow patches
    for _ in range(35):
        px = random.randint(80, 220)
        py = random.randint(60, 240)
        pr = random.randint(8, 22)
        draw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(225, 215, 45, 180))
    img_mosaic = img_mosaic.filter(ImageFilter.GaussianBlur(2))
    img_mosaic.save(os.path.join(output_dir, "soybean_yellow_mosaic.jpg"), quality=95)

    print("Sample leaves generated successfully in", output_dir)

if __name__ == "__main__":
    make_sample_images()
