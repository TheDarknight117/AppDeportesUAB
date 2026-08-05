import os
from PIL import Image

def generate_icons():
    logo_path = r"Z:\AppDeportes\icons logos\pwa logo.png"
    public_dir = r"Z:\AppDeportes\public"
    
    if not os.path.exists(logo_path):
        print(f"Error: {logo_path} does not exist.")
        return
        
    img = Image.open(logo_path)
    width, height = img.size
    print(f"Original logo dimensions: {width}x{height}")
    
    # Save resized PWA versions in public folder
    size_192 = (192, 192)
    size_512 = (512, 512)
    
    icon_192 = img.resize(size_192, Image.Resampling.LANCZOS)
    icon_192.save(os.path.join(public_dir, "pwa-192x192.png"), "PNG")
    print("Generated pwa-192x192.png")
    
    icon_512 = img.resize(size_512, Image.Resampling.LANCZOS)
    icon_512.save(os.path.join(public_dir, "pwa-512x512.png"), "PNG")
    print("Generated pwa-512x512.png")
    
    # Also save as apple-touch-icon.png
    img.resize((180, 180), Image.Resampling.LANCZOS).save(os.path.join(public_dir, "apple-touch-icon.png"), "PNG")
    print("Generated apple-touch-icon.png")

if __name__ == '__main__':
    generate_icons()
