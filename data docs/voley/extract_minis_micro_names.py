import docx
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

def extract_micro_headers():
    filepath = r"Z:\AppDeportes\data docs\voley\MICROCICLOS VOLEIBOL MINIS 7MO.B (1).docx"
    doc = docx.Document(filepath)
    
    print("=== MICRO HEADERS IN MICROCICLOS DOC ===")
    for idx, p in enumerate(doc.paragraphs):
        text = p.text.strip()
        if re.search(r'\bmicro\b', text, re.IGNORECASE):
            print(f"P{idx}: {text}")
            
    print("\n=== TOTAL TABLES IN MICROCICLOS DOC ===")
    print(len(doc.tables))

if __name__ == '__main__':
    extract_micro_headers()
