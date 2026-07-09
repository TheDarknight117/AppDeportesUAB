import os
from PIL import Image

def find_large():
    media_dir = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_media"
    
    images = []
    for f in os.listdir(media_dir):
        path = os.path.join(media_dir, f)
        try:
            with Image.open(path) as img:
                w, h = img.size
                aspect = w / h if h > 0 else 0
                images.append((f, os.path.getsize(path), w, h, aspect))
        except Exception as e:
            pass
            
    # Sort by size in descending order
    images.sort(key=lambda x: x[1], reverse=True)
    
    print("=== TOP 20 LARGEST IMAGES ===")
    print(f"{'Filename':<15} | {'Size (KB)':<10} | {'Dimensions':<12} | {'Aspect Ratio':<12}")
    print("-" * 60)
    for name, size, w, h, aspect in images[:25]:
        print(f"{name:<15} | {size/1024:<10.1f} | {w}x{h:<6} | {aspect:<12.2f}")

if __name__ == '__main__':
    find_large()
