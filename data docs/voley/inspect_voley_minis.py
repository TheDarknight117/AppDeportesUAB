import docx
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

def inspect_minis():
    folder = r"Z:\AppDeportes\data docs\voley"
    minis_files = [
        "MACROCICLO VOLEIBOL MINIS 7MO.B (1).docx",
        "MESOCICLO VOLEIBOL MINIS 7MO (1).docx",
        "MICROCICLOS VOLEIBOL MINIS 7MO.B (1).docx"
    ]
    
    for filename in minis_files:
        path = os.path.join(folder, filename)
        if not os.path.exists(path):
            print(f"File not found: {filename}")
            continue
            
        doc = docx.Document(path)
        print(f"\nFILE: {filename}")
        print(f"  Paragraphs: {len(doc.paragraphs)}")
        print(f"  Tables: {len(doc.tables)}")
        
        # Print first few paragraphs
        print("  Paragraphs Sample:")
        count = 0
        for p in doc.paragraphs[:15]:
            text = p.text.strip()
            if text:
                print(f"    - {text}")
                count += 1
                if count >= 6:
                    break
                    
        # Print table headers
        for idx, table in enumerate(doc.tables[:3]):
            rows = len(table.rows)
            cols = len(table.columns) if rows > 0 else 0
            first_cell = ""
            if rows > 0 and len(table.rows[0].cells) > 0:
                first_cell = table.rows[0].cells[0].text.strip().replace('\n', ' ')
            print(f"  Table {idx}: {rows} rows x {cols} cols | First cell: '{first_cell[:60]}'")
            
        print("-" * 60)

if __name__ == '__main__':
    inspect_minis()
