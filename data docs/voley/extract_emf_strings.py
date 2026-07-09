import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_strings_from_emf(file_path):
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return
        
    with open(file_path, 'rb') as f:
        data = f.read()
        
    # EMF strings can be ascii or utf-16 (unicode)
    # Let's search for ascii strings first
    ascii_strings = re.findall(b'[a-zA-Z0-9\x80-\xff\s\-\.\,\/\:\(\)\%]{4,}', data)
    
    # Also find UTF-16-LE strings (common in EMF)
    unicode_strings = []
    # UTF-16 strings will have a null byte after each character
    # We find sequences of (char + null)
    # Let's search using regex on decoded or raw
    for match in re.finditer(b'(?:[a-zA-Z0-9\x80-\xff\s\-\.\,\/\:\(\)\%]\x00){4,}', data):
        try:
            val = match.group().decode('utf-16le').strip()
            if len(val) >= 4:
                unicode_strings.append(val)
        except Exception:
            pass
            
    print(f"\n=== STRINGS IN {os.path.basename(file_path)} ===")
    print("--- UTF-16 Strings (Sample) ---")
    for s in unicode_strings[:100]:
        print(s)
        
    print("\n--- ASCII Strings (Sample) ---")
    count = 0
    for s in ascii_strings:
        try:
            val = s.decode('utf-8').strip()
            if len(val) >= 4 and not val.startswith('EMF'):
                print(val)
                count += 1
                if count >= 50:
                    break
        except Exception:
            pass

def main():
    media_dir = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_media"
    
    # We look for image1.emf to image5.emf
    for i in range(1, 5):
        file_path = os.path.join(media_dir, f"image{i}.emf")
        if os.path.exists(file_path):
            extract_strings_from_emf(file_path)
            print("="*60)

if __name__ == '__main__':
    main()
