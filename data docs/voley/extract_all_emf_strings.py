import os
import re
import sys

def extract_all():
    media_dir = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_media"
    output_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_emf_all.txt"
    
    with open(output_path, 'w', encoding='utf-8') as outfile:
        outfile.write("EMF TEXT STRINGS EXTRACTION\n")
        outfile.write("="*80 + "\n\n")
        
        # Loop through all 32 EMF images
        for i in range(1, 33):
            file_name = f"image{i}.emf"
            file_path = os.path.join(media_dir, file_name)
            if not os.path.exists(file_path):
                continue
                
            outfile.write(f"FILE: {file_name}\n")
            outfile.write("-" * 40 + "\n")
            
            with open(file_path, 'rb') as f:
                data = f.read()
                
            # Decode to UTF-16LE, ignoring errors
            text_decoded = data.decode('utf-16le', errors='ignore')
            
            # Find clean strings
            found_strings = re.findall(r'[a-zA-Z0-9áéíóúÁÉÍÓÚñÑüÜ\s\-.,/:\(\)%\'´’]{4,}', text_decoded)
            
            seen = set()
            for s in found_strings:
                s_clean = s.strip()
                if not s_clean:
                    continue
                # Skip font names
                if s_clean in ['Times New Roman', 'Arial', 'Calibri', 'Symbol', 'Wingdings', 'Courier New', 'MS Gothic']:
                    continue
                # Skip long sequences of numbers or weird EMF markers if any
                if len(s_clean) < 4:
                    continue
                # Deduplicate case-insensitively
                s_lower = s_clean.lower()
                if s_lower in seen:
                    continue
                seen.add(s_lower)
                outfile.write(f"  {s_clean}\n")
                
            outfile.write("="*80 + "\n\n")
            
    print(f"All EMF text strings extracted successfully to {output_path}")

if __name__ == '__main__':
    extract_all()
