import os
import re

def parse_microcycles():
    media_dir = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_media"
    
    # We will search for references to Microciclo N or Microciclo in all 32 EMF files
    results = {}
    for i in range(1, 33):
        file_name = f"image{i}.emf"
        file_path = os.path.join(media_dir, file_name)
        if not os.path.exists(file_path):
            continue
            
        with open(file_path, 'rb') as f:
            data = f.read()
            
        text = data.decode('utf-16le', errors='ignore')
        
        # Search for pattern like Microciclo ...
        matches = re.findall(r'Microciclo\s+([A-Za-z0-9\-\s]+)', text, re.IGNORECASE)
        # Also search for "Mesociclo ..."
        meso_matches = re.findall(r'Mesociclo\s+([A-Za-z0-9\-\s]+)', text, re.IGNORECASE)
        
        if matches or meso_matches:
            results[file_name] = {
                "microcycles": [m.strip() for m in matches if m.strip()],
                "mesocycles": [m.strip() for m in meso_matches if m.strip()]
            }
            
    print("=== EXTRACTED WEEKS AND MICROCYCLES ===")
    for fn, info in sorted(results.items(), key=lambda x: int(re.search(r'\d+', x[0]).group())):
        print(f"{fn}:")
        if info["mesocycles"]:
            print(f"  Mesocycles: {info['mesocycles']}")
        if info["microcycles"]:
            print(f"  Microcycles: {info['microcycles']}")

if __name__ == '__main__':
    parse_microcycles()
