import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def identify_weeks():
    media_dir = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_media"
    
    mappings = []
    for i in range(7, 33):
        file_name = f"image{i}.emf"
        file_path = os.path.join(media_dir, file_name)
        if not os.path.exists(file_path):
            continue
            
        with open(file_path, 'rb') as f:
            data = f.read()
            
        text = data.decode('utf-16le', errors='ignore')
        
        # Search for week indicator
        # Typically something like "1 Entrante" or "O-21" or similar
        week_num = None
        micro_type = None
        meso_name = None
        
        match_letter_num = re.search(r'([OARCeoar]\s*-\s*\d+)', text)
        match_num = re.search(r'(\d+)\s+(Entrante|Desarrollador|Estabilizador|Control|Precompetitivo)', text, re.IGNORECASE)
        match_num_alt = re.search(r'(Entrante|Desarrollador|Estabilizador|Control|Precompetitivo)\s+(\d+)', text, re.IGNORECASE)
        
        if match_letter_num:
            val = match_letter_num.group(1).replace(" ", "")
            micro_type = val[0]
            week_num = int(re.search(r'\d+', val).group())
        elif match_num:
            week_num = int(match_num.group(1))
            meso_name = match_num.group(2)
        elif match_num_alt:
            week_num = int(match_num_alt.group(2))
            meso_name = match_num_alt.group(1)
            
        # Fallbacks for specific images
        if not week_num:
            words = re.split(r'\s+', text)
            for idx, word in enumerate(words):
                if "microciclo" in word.lower():
                    sub = " ".join(words[idx:idx+5])
                    num_match = re.search(r'\b\d+\b', sub)
                    if num_match:
                        week_num = int(num_match.group())
                        break
                        
        mappings.append({
            "file": file_name,
            "week": week_num,
            "type": micro_type,
            "meso": meso_name,
            "raw_sample": text.replace('\n', ' ')[:200]
        })
        
    print("=== MAPPED MICROCYCLES BY WEEK ===")
    for m in sorted(mappings, key=lambda x: x["week"] if x["week"] is not None else 99):
        print(f"Week {m['week']}: File={m['file']} | Type={m['type']} | Meso={m['meso']}")

if __name__ == '__main__':
    identify_weeks()
