import docx
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

def extract_meso_headers():
    filepath = r"Z:\AppDeportes\data docs\voley\MESOCICLO VOLEIBOL MINIS 7MO (1).docx"
    doc = docx.Document(filepath)
    
    print("=== MESOCICLO HEADERS IN MESOCICLOS DOC ===")
    for idx, p in enumerate(doc.paragraphs):
        text = p.text.strip()
        if re.search(r'\bmesociclo\b', text, re.IGNORECASE):
            print(f"P{idx}: {text}")
            
    print("\n=== TOTAL TABLES IN MESOCICLOS DOC ===")
    print(len(doc.tables))

if __name__ == '__main__':
    extract_meso_headers()
