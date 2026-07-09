import docx
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

def find_semana_info():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    print("=== PARAGRAPH SEMANA HEADERS ===")
    for i, p in enumerate(doc.paragraphs):
        text = p.text.strip()
        if re.search(r'\bsemana\b', text, re.IGNORECASE):
            print(f"P{i}: {text[:120]}")
            
    print("\n=== TABLE 14 SEMANA HEADERS ===")
    if len(doc.tables) > 14:
        table = doc.tables[14]
        for r_idx, row in enumerate(table.rows):
            # Check cell 0
            text = row.cells[0].text.strip().replace('\n', ' ')
            if re.search(r'\bsemana\b', text, re.IGNORECASE):
                print(f"Row {r_idx}: {text[:120]}")
                
if __name__ == '__main__':
    find_semana_info()
