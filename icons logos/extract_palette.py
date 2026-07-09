import os
import sys
from PIL import Image
import shutil

# Reconfigure stdout to use utf-8
sys.stdout.reconfigure(encoding='utf-8')

def extract_dominant_colors(image_path, num_colors=10):
    img = Image.open(image_path)
    # Resize image to speed up processing
    img = img.resize((100, 100))
    # Convert to RGB if it isn't
    img = img.convert('RGB')
    
    # Get colors
    colors = img.getcolors(100 * 100)
    # Sort by frequency
    sorted_colors = sorted(colors, key=lambda x: x[0], reverse=True)
    
    # Filter out pure whites/blacks if they represent background
    filtered_colors = []
    for count, rgb in sorted_colors:
        r, g, b = rgb
        # Skip very white or very black colors
        if (r > 240 and g > 240 and b > 240) or (r < 15 and g < 15 and b < 15):
            continue
        filtered_colors.append((count, rgb))
        if len(filtered_colors) >= num_colors:
            break
            
    print(f"\nDominant colors in {os.path.basename(image_path)}:")
    for count, rgb in filtered_colors[:5]:
        r, g, b = rgb
        hex_color = f"#{r:02x}{g:02x}{b:02x}"
        print(f"  Hex: {hex_color} | RGB: {rgb} | Count: {count}")

def main():
    img_path = r"Z:\AppDeportes\icons logos\IMG-20260626-WA0065.jpg"
    img2_path = r"Z:\AppDeportes\icons logos\IMG-20260626-WA0062.jpg"
    
    public_dir = r"Z:\AppDeportes\public"
    os.makedirs(public_dir, exist_ok=True)
    
    # Copy images to public directory so we can use them as assets
    shutil.copy(img_path, os.path.join(public_dir, "logo.jpg"))
    shutil.copy(img2_path, os.path.join(public_dir, "logo2.jpg"))
    print("Copied logo files to public directory.")
    
    extract_dominant_colors(img_path)
    extract_dominant_colors(img2_path)

if __name__ == '__main__':
    main()
