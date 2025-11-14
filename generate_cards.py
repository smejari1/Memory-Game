from PIL import Image, ImageDraw, ImageFont
import os
import math

# Create images directory if it doesn't exist
os.makedirs("images", exist_ok=True)

# Card dimensions
CARD_WIDTH = 200
CARD_HEIGHT = 200

# Enhanced pink color palette
PINK_BG = (255, 240, 245)  # Softer light pink background
PINK_DARK = (255, 105, 180)  # Hot pink
PINK_LIGHT = (255, 228, 225)  # Misty rose
PINK_ACCENT = (255, 20, 147)  # Deep pink
PINK_PASTEL = (255, 182, 193)  # Light pink
WHITE = (255, 255, 255)
CREAM = (255, 248, 220)  # Warmer cream
BROWN = (139, 90, 43)
YELLOW = (255, 255, 153)  # Light yellow for highlights
PEACH = (255, 218, 185)  # Peach for cheeks

def create_card_back():
    """Create a cuter card back image"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    # Draw cute polka dot pattern
    for i in range(0, CARD_WIDTH, 30):
        for j in range(0, CARD_HEIGHT, 30):
            draw.ellipse([i-8, j-8, i+8, j+8], fill=PINK_LIGHT, outline=PINK_DARK, width=1)
    
    # Draw a big cute heart in center
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Left side of heart
    draw.ellipse([center_x-25, center_y-15, center_x-5, center_y+5], fill=PINK_DARK, outline=PINK_ACCENT, width=2)
    # Right side of heart
    draw.ellipse([center_x+5, center_y-15, center_x+25, center_y+5], fill=PINK_DARK, outline=PINK_ACCENT, width=2)
    # Bottom point of heart
    points = [
        (center_x, center_y+15),
        (center_x-20, center_y+5),
        (center_x-15, center_y+10),
        (center_x, center_y+20),
        (center_x+15, center_y+10),
        (center_x+20, center_y+5),
    ]
    draw.polygon(points, fill=PINK_DARK, outline=PINK_ACCENT, width=2)
    
    # Add sparkles around heart
    sparkle_positions = [(center_x-40, center_y-30), (center_x+40, center_y-30), 
                         (center_x-40, center_y+30), (center_x+40, center_y+30)]
    for x, y in sparkle_positions:
        draw.ellipse([x-3, y-3, x+3, y+3], fill=WHITE)
        draw.line([x-6, y, x+6, y], fill=WHITE, width=2)
        draw.line([x, y-6, x, y+6], fill=WHITE, width=2)
    
    img.save("images/back.png")
    print("Created back.png")

def create_pancake_card():
    """Create a cuter pancake card with face"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Stack of 3 cute pancakes
    for i in range(3):
        y_offset = center_y - 20 + (i * 12)
        # Pancake with gradient effect
        draw.ellipse([center_x-45, y_offset-10, center_x+45, y_offset+10], 
                    fill=CREAM, outline=BROWN, width=2)
        # Add texture lines
        for j in range(3):
            y_line = y_offset - 5 + (j * 5)
            draw.arc([center_x-40, y_line-2, center_x+40, y_line+2], 0, 180, fill=(200, 180, 140), width=1)
    
    # Pink syrup dripping
    draw.ellipse([center_x-25, center_y-35, center_x+25, center_y-20], fill=PINK_DARK)
    # Drip effect
    draw.ellipse([center_x-8, center_y-20, center_x+8, center_y-12], fill=PINK_DARK)
    draw.ellipse([center_x-5, center_y-12, center_x+5, center_y-8], fill=PINK_DARK)
    
    # Cute face on top pancake
    # Eyes
    draw.ellipse([center_x-12, center_y-30, center_x-6, center_y-24], fill=(50, 50, 50))
    draw.ellipse([center_x+6, center_y-30, center_x+12, center_y-24], fill=(50, 50, 50))
    # Cheeks
    draw.ellipse([center_x-20, center_y-22, center_x-14, center_y-16], fill=PEACH)
    draw.ellipse([center_x+14, center_y-22, center_x+20, center_y-16], fill=PEACH)
    # Smile
    draw.arc([center_x-10, center_y-20, center_x+10, center_y-10], 0, 180, fill=(50, 50, 50), width=2)
    
    # Sparkles
    for x, y in [(center_x-50, center_y-50), (center_x+50, center_y-50)]:
        draw.ellipse([x-2, y-2, x+2, y+2], fill=WHITE)
    
    img.save("images/img1.png")
    print("Created img1.png (Pancakes)")

def create_lollipop_card():
    """Create a cuter lollipop card"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Lollipop stick
    draw.rectangle([center_x-4, center_y+25, center_x+4, center_y+55], fill=BROWN)
    draw.rectangle([center_x-3, center_y+25, center_x+3, center_y+55], fill=(160, 110, 60))
    
    # Big lollipop circle with gradient
    draw.ellipse([center_x-40, center_y-40, center_x+40, center_y+40], 
                fill=PINK_DARK, outline=WHITE, width=4)
    # Inner highlight
    draw.ellipse([center_x-30, center_y-35, center_x-10, center_y-15], fill=PINK_LIGHT)
    
    # Cute spiral pattern
    for i in range(0, 360, 20):
        angle = math.radians(i)
        x1 = center_x + 15 * math.cos(angle)
        y1 = center_y + 15 * math.sin(angle)
        x2 = center_x + 35 * math.cos(angle)
        y2 = center_y + 35 * math.sin(angle)
        draw.line([x1, y1, x2, y2], fill=WHITE, width=3)
    
    # Cute face
    # Eyes
    draw.ellipse([center_x-15, center_y-10, center_x-8, center_y-3], fill=WHITE)
    draw.ellipse([center_x+8, center_y-10, center_x+15, center_y-3], fill=WHITE)
    draw.ellipse([center_x-12, center_y-10, center_x-9, center_y-7], fill=(50, 50, 50))
    draw.ellipse([center_x+9, center_y-10, center_x+12, center_y-7], fill=(50, 50, 50))
    # Cheeks
    draw.ellipse([center_x-25, center_y+5, center_x-18, center_y+12], fill=PEACH)
    draw.ellipse([center_x+18, center_y+5, center_x+25, center_y+12], fill=PEACH)
    # Smile
    draw.arc([center_x-12, center_y+8, center_x+12, center_y+20], 0, 180, fill=WHITE, width=3)
    
    img.save("images/img2.png")
    print("Created img2.png (Lollipop)")

def create_donut_card():
    """Create a cuter donut card"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Outer donut with texture
    draw.ellipse([center_x-55, center_y-55, center_x+55, center_y+55], 
                fill=CREAM, outline=BROWN, width=3)
    # Inner highlight
    draw.ellipse([center_x-50, center_y-50, center_x+50, center_y+50], 
                fill=(250, 240, 200), outline=(220, 200, 160), width=1)
    
    # Inner hole
    draw.ellipse([center_x-28, center_y-28, center_x+28, center_y+28], 
                fill=PINK_BG, outline=PINK_BG)
    
    # Pink frosting on top with drips
    draw.ellipse([center_x-55, center_y-65, center_x+55, center_y-45], 
                fill=PINK_DARK, outline=PINK_ACCENT, width=2)
    # Frosting drips
    for i in range(5):
        x = center_x - 40 + (i * 20)
        draw.ellipse([x-5, center_y-45, x+5, center_y-35], fill=PINK_DARK)
    
    # Colorful sprinkles
    sprinkle_colors = [WHITE, YELLOW, PINK_LIGHT, (255, 200, 220)]
    for i in range(12):
        angle = math.radians(i * 30)
        x = center_x + 40 * math.cos(angle)
        y = center_y + 40 * math.sin(angle)
        color = sprinkle_colors[i % len(sprinkle_colors)]
        draw.ellipse([x-4, y-4, x+4, y+4], fill=color, outline=(200, 200, 200), width=1)
        # Add highlight
        draw.ellipse([x-2, y-5, x, y-3], fill=WHITE)
    
    # Cute face
    # Eyes
    draw.ellipse([center_x-18, center_y-15, center_x-10, center_y-7], fill=(50, 50, 50))
    draw.ellipse([center_x+10, center_y-15, center_x+18, center_y-7], fill=(50, 50, 50))
    # Highlight in eyes
    draw.ellipse([center_x-16, center_y-13, center_x-13, center_y-10], fill=WHITE)
    draw.ellipse([center_x+13, center_y-13, center_x+16, center_y-10], fill=WHITE)
    # Smile
    draw.arc([center_x-15, center_y-5, center_x+15, center_y+10], 0, 180, fill=(50, 50, 50), width=3)
    
    img.save("images/img3.png")
    print("Created img3.png (Donut)")

def create_cupcake_card():
    """Create a cuter cupcake card"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Cupcake wrapper with pattern
    points = [
        (center_x-35, center_y+25),
        (center_x-30, center_y+50),
        (center_x+30, center_y+50),
        (center_x+35, center_y+25),
    ]
    draw.polygon(points, fill=PINK_LIGHT, outline=PINK_DARK, width=2)
    # Wrapper stripes
    for i in range(3):
        y = center_y + 30 + (i * 6)
        draw.line([center_x-28, y, center_x+28, y], fill=PINK_DARK, width=1)
    
    # Cupcake base
    draw.ellipse([center_x-35, center_y+15, center_x+35, center_y+35], 
                fill=CREAM, outline=BROWN, width=2)
    # Base texture
    for i in range(4):
        x = center_x - 25 + (i * 15)
        draw.arc([x-5, center_y+18, x+5, center_y+28], 0, 180, fill=(240, 230, 200), width=1)
    
    # Pink frosting swirl with multiple layers
    draw.ellipse([center_x-40, center_y-25, center_x+40, center_y+15], 
                fill=PINK_DARK, outline=PINK_ACCENT, width=2)
    # Swirl effect
    for i in range(3):
        angle = i * 120
        x = center_x + 20 * math.cos(math.radians(angle))
        y = center_y - 5 + 10 * math.sin(math.radians(angle))
        draw.ellipse([x-8, y-8, x+8, y+8], fill=PINK_LIGHT)
    
    # Cherry on top with stem
    draw.ellipse([center_x-10, center_y-35, center_x+10, center_y-15], fill=PINK_ACCENT, outline=(200, 0, 100), width=2)
    draw.line([center_x, center_y-35, center_x, center_y-45], fill=(34, 139, 34), width=3)
    # Leaf
    draw.ellipse([center_x-3, center_y-48, center_x+8, center_y-42], fill=(144, 238, 144))
    
    # Sparkles
    for x, y in [(center_x-50, center_y-40), (center_x+50, center_y-40)]:
        draw.ellipse([x-2, y-2, x+2, y+2], fill=WHITE)
        draw.line([x-4, y, x+4, y], fill=WHITE, width=1)
        draw.line([x, y-4, x, y+4], fill=WHITE, width=1)
    
    img.save("images/img4.png")
    print("Created img4.png (Cupcake)")

def create_ice_cream_card():
    """Create a cuter ice cream card"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Cone with pattern
    points = [
        (center_x, center_y+45),
        (center_x-25, center_y+15),
        (center_x+25, center_y+15),
    ]
    draw.polygon(points, fill=CREAM, outline=BROWN, width=2)
    # Cone lines
    for i in range(3):
        y = center_y + 20 + (i * 8)
        x_offset = (y - center_y - 15) * 0.8
        draw.line([center_x-x_offset, y, center_x+x_offset, y], fill=(200, 160, 120), width=1)
    
    # Ice cream scoop
    draw.ellipse([center_x-35, center_y-25, center_x+35, center_y+25], 
                fill=PINK_DARK, outline=WHITE, width=3)
    # Highlight
    draw.ellipse([center_x-25, center_y-20, center_x-10, center_y-5], fill=PINK_LIGHT)
    
    # Top swirl
    draw.ellipse([center_x-30, center_y-40, center_x+30, center_y-20], 
                fill=PINK_LIGHT, outline=PINK_ACCENT, width=2)
    
    # Cute face
    # Eyes
    draw.ellipse([center_x-12, center_y-10, center_x-5, center_y-3], fill=WHITE)
    draw.ellipse([center_x+5, center_y-10, center_x+12, center_y-3], fill=WHITE)
    draw.ellipse([center_x-10, center_y-10, center_x-7, center_y-7], fill=(50, 50, 50))
    draw.ellipse([center_x+7, center_y-10, center_x+10, center_y-7], fill=(50, 50, 50))
    # Cheeks
    draw.ellipse([center_x-20, center_y+5, center_x-13, center_y+12], fill=PEACH)
    draw.ellipse([center_x+13, center_y+5, center_x+20, center_y+12], fill=PEACH)
    # Smile
    draw.arc([center_x-10, center_y+8, center_x+10, center_y+18], 0, 180, fill=WHITE, width=3)
    
    img.save("images/img5.png")
    print("Created img5.png (Ice Cream)")

def create_candy_card():
    """Create a cuter candy card"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Candy wrapper with cute pattern
    draw.rectangle([center_x-30, center_y-20, center_x+30, center_y+20], 
                  fill=PINK_DARK, outline=WHITE, width=3)
    # Diagonal stripes
    for i in range(-20, 25, 8):
        draw.line([center_x-30, center_y+i, center_x+30, center_y+i-10], fill=PINK_LIGHT, width=2)
        draw.line([center_x-30, center_y+i+10, center_x+30, center_y+i], fill=PINK_LIGHT, width=2)
    
    # Wrapper ends with twist
    draw.ellipse([center_x-30, center_y-20, center_x-18, center_y+20], fill=PINK_ACCENT, outline=WHITE, width=2)
    draw.ellipse([center_x+18, center_y-20, center_x+30, center_y+20], fill=PINK_ACCENT, outline=WHITE, width=2)
    # Twist lines
    for i in range(3):
        y = center_y - 15 + (i * 10)
        draw.line([center_x-30, y, center_x-18, y], fill=WHITE, width=1)
        draw.line([center_x+18, y, center_x+30, y], fill=WHITE, width=1)
    
    # Heart decoration
    draw.ellipse([center_x-8, center_y-8, center_x-2, center_y-2], fill=WHITE)
    draw.ellipse([center_x+2, center_y-8, center_x+8, center_y-2], fill=WHITE)
    points = [
        (center_x, center_y+3),
        (center_x-6, center_y-2),
        (center_x-4, center_y),
        (center_x, center_y+5),
        (center_x+4, center_y),
        (center_x+6, center_y-2),
    ]
    draw.polygon(points, fill=WHITE)
    
    img.save("images/img6.png")
    print("Created img6.png (Candy)")

def create_cake_slice_card():
    """Create a cuter cake slice card"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Cake slice with layers
    points = [
        (center_x-35, center_y+25),
        (center_x+35, center_y+25),
        (center_x+25, center_y-35),
        (center_x-25, center_y-35),
    ]
    draw.polygon(points, fill=CREAM, outline=BROWN, width=2)
    # Layer lines
    for i in range(2):
        y = center_y - 10 + (i * 15)
        x1 = center_x - 30 + (i * 5)
        x2 = center_x + 30 - (i * 5)
        draw.line([x1, y, x2, y], fill=(240, 220, 180), width=2)
    
    # Pink frosting on top
    top_points = [
        (center_x-25, center_y-35),
        (center_x+25, center_y-35),
        (center_x+20, center_y-45),
        (center_x-20, center_y-45),
    ]
    draw.polygon(top_points, fill=PINK_DARK, outline=PINK_ACCENT, width=2)
    # Frosting decoration
    for i in range(3):
        x = center_x - 15 + (i * 15)
        draw.ellipse([x-4, center_y-42, x+4, center_y-38], fill=WHITE)
        # Sparkle
        draw.ellipse([x-1, center_y-44, x+1, center_y-42], fill=YELLOW)
    
    # Side frosting
    side_points = [
        (center_x+35, center_y+25),
        (center_x+25, center_y-35),
        (center_x+20, center_y-45),
        (center_x+30, center_y+20),
    ]
    draw.polygon(side_points, fill=PINK_LIGHT, outline=PINK_DARK, width=1)
    
    # Cute face
    # Eyes
    draw.ellipse([center_x-12, center_y-5, center_x-5, center_y+2], fill=(50, 50, 50))
    draw.ellipse([center_x+5, center_y-5, center_x+12, center_y+2], fill=(50, 50, 50))
    # Highlight
    draw.ellipse([center_x-10, center_y-4, center_x-8, center_y-2], fill=WHITE)
    draw.ellipse([center_x+8, center_y-4, center_x+10, center_y-2], fill=WHITE)
    # Cheeks
    draw.ellipse([center_x-18, center_y+5, center_x-12, center_y+11], fill=PEACH)
    draw.ellipse([center_x+12, center_y+5, center_x+18, center_y+11], fill=PEACH)
    # Smile
    draw.arc([center_x-10, center_y+8, center_x+10, center_y+18], 0, 180, fill=(50, 50, 50), width=2)
    
    img.save("images/img7.png")
    print("Created img7.png (Cake Slice)")

def create_macaroon_card():
    """Create a cuter macaroon card"""
    img = Image.new('RGB', (CARD_WIDTH, CARD_HEIGHT), PINK_BG)
    draw = ImageDraw.Draw(img)
    
    center_x, center_y = CARD_WIDTH // 2, CARD_HEIGHT // 2
    
    # Bottom macaroon with texture
    draw.ellipse([center_x-40, center_y+8, center_x+40, center_y+28], 
                fill=PINK_LIGHT, outline=PINK_DARK, width=2)
    # Texture on bottom
    for i in range(5):
        x = center_x - 30 + (i * 15)
        draw.arc([x-5, center_y+10, x+5, center_y+20], 0, 180, fill=(240, 200, 220), width=1)
    
    # Top macaroon
    draw.ellipse([center_x-40, center_y-28, center_x+40, center_y-8], 
                fill=PINK_LIGHT, outline=PINK_DARK, width=2)
    # Texture on top
    for i in range(5):
        x = center_x - 30 + (i * 15)
        draw.arc([x-5, center_y-20, x+5, center_y-10], 0, 180, fill=(240, 200, 220), width=1)
    
    # Filling with visible layers
    draw.ellipse([center_x-35, center_y-8, center_x+35, center_y+8], 
                fill=PINK_DARK, outline=PINK_ACCENT, width=2)
    # Filling highlight
    draw.ellipse([center_x-30, center_y-5, center_x-15, center_y+5], fill=PINK_LIGHT)
    
    # Decorative dots
    for i in range(6):
        x = center_x - 25 + (i * 10)
        draw.ellipse([x-3, center_y-2, x+3, center_y+2], fill=WHITE)
        # Highlight on dots
        draw.ellipse([x-2, center_y-3, x, center_y-1], fill=(255, 240, 255))
    
    # Cute face
    # Eyes
    draw.ellipse([center_x-10, center_y-3, center_x-4, center_y+3], fill=(50, 50, 50))
    draw.ellipse([center_x+4, center_y-3, center_x+10, center_y+3], fill=(50, 50, 50))
    # Highlight
    draw.ellipse([center_x-8, center_y-2, center_x-6, center_y], fill=WHITE)
    draw.ellipse([center_x+6, center_y-2, center_x+8, center_y], fill=WHITE)
    # Cheeks
    draw.ellipse([center_x-18, center_y, center_x-12, center_y+6], fill=PEACH)
    draw.ellipse([center_x+12, center_y, center_x+18, center_y+6], fill=PEACH)
    
    img.save("images/img8.png")
    print("Created img8.png (Macaroon)")

if __name__ == "__main__":
    print("Generating cute pink aesthetic card images...")
    create_card_back()
    create_pancake_card()
    create_lollipop_card()
    create_donut_card()
    create_cupcake_card()
    create_ice_cream_card()
    create_candy_card()
    create_cake_slice_card()
    create_macaroon_card()
    print("\nAll cute card images generated successfully!")
