import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_numbers_and_text(file_path):
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return
        
    with open(file_path, 'rb') as f:
        data = f.read()
        
    text = data.decode('utf-16le', errors='ignore')
    
    # Let's extract lines that have numbers or minutes (represented by ')
    lines = text.split('\n')
    print(f"=== DETAILED STRINGS IN {os.path.basename(file_path)} ===")
    for line in lines:
        line_clean = line.strip()
        if not line_clean:
            continue
        # Skip font names
        if line_clean in ['Times New Roman', 'Arial', 'Calibri', 'Symbol', 'Wingdings', 'Courier New', 'MS Gothic']:
            continue
        # Print lines that contain digits, percent, or minutes
        if re.search(r'\d', line_clean) or '´' in line_clean or '%' in line_clean or 'total' in line_clean.lower():
            print(f"  {line_clean}")

def main():
    media_dir = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_media"
    
    # Let's inspect image2 (Entrante Meso), image7 (Week 4), image15 (Week 16), image27 (Week 26)
    for name in ["image2.emf", "image7.emf", "image15.emf", "image27.emf"]:
        file_path = os.path.join(media_dir, name)
        extract_numbers_and_text(file_path)
        print("="*60)

if __name__ == '__main__':
    main()
