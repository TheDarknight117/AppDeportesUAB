import docx
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

def inspect_minis_acts():
    folder = r"Z:\AppDeportes\data docs\voley"
    files = [
        "ACTIVIDAD E.P.F.ESPECIFICA VOLEIBOL MINIS MICROCILO PREPARACIÓN ESPECIFICA.docx",
        "ACTIVIDADES E.P.F.GENERAL VOLEIBOL MINIS MICROCICLO.docx"
    ]
    
    for filename in files:
        path = os.path.join(folder, filename)
        if not os.path.exists(path):
            print(f"File not found: {filename}")
            continue
            
        doc = docx.Document(path)
        print(f"\nFILE: {filename}")
        print(f"  Paragraphs: {len(doc.paragraphs)}")
        print(f"  Tables: {len(doc.tables)}")
        
        # Print first 15 paragraphs
        print("  Paragraphs Sample:")
        count = 0
        for p in doc.paragraphs[:20]:
            text = p.text.strip()
            if text:
                print(f"    - {text[:100]}")
                count += 1
                if count >= 8:
                    break
                    
        # Print table headers
        for idx, table in enumerate(doc.tables[:2]):
            rows = len(table.rows)
            cols = len(table.columns) if rows > 0 else 0
            first_cell = ""
            if rows > 0 and len(table.rows[0].cells) > 0:
                first_cell = table.rows[0].cells[0].text.strip().replace('\n', ' ')
            print(f"  Table {idx}: {rows} rows x {cols} cols | First cell: '{first_cell[:60]}'")
            
        print("-" * 60)

if __name__ == '__main__':
    inspect_minis_acts()
