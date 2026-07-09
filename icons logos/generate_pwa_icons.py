import os
from PIL import Image

def generate_icons():
    logo_path = r"Z:\AppDeportes\icons logos\IMG-20260626-WA0065.jpg"
    public_dir = r"Z:\AppDeportes\public"
    
    if not os.path.exists(logo_path):
        print(f"Error: {logo_path} does not exist.")
        return
        
    img = Image.open(logo_path)
    width, height = img.size
    print(f"Original logo dimensions: {width}x{height}")
    
    # The logo has a white icon on the left and text on the right.
    # A perfect square from the left edge (x=0 to x=height) will isolate the icon.
    # Let's add a small margin or just take 0 to height.
    # Usually the icon is in the left square.
    crop_square = (0, 0, height, height)
    icon_img = img.crop(crop_square)
    
    # Save resized versions in public folder
    size_192 = (192, 192)
    size_512 = (512, 512)
    
    icon_192 = icon_img.resize(size_192, Image.Resampling.LANCZOS)
    icon_192.save(os.path.join(public_dir, "pwa-192x192.png"), "PNG")
    print("Generated pwa-192x192.png")
    
    icon_512 = icon_img.resize(size_512, Image.Resampling.LANCZOS)
    icon_512.save(os.path.join(public_dir, "pwa-512x512.png"), "PNG")
    print("Generated pwa-512x512.png")
    
    # Also save as apple-touch-icon.png
    icon_img.resize((180, 180), Image.Resampling.LANCZOS).save(os.path.join(public_dir, "apple-touch-icon.png"), "PNG")
    print("Generated apple-touch-icon.png")

if __name__ == '__main__':
    generate_icons()
