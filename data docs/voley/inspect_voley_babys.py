import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def inspect_doc():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    print(f"Total Paragraphs: {len(doc.paragraphs)}")
    print(f"Total Tables: {len(doc.tables)}")
    
    print("\n--- FIRST 20 PARAGRAPHS ---")
    for i, p in enumerate(doc.paragraphs[:20]):
        text = p.text.strip()
        if text:
            print(f"P{i}: {text}")
            
    print("\n--- TABLES SUMMARY ---")
    for i, table in enumerate(doc.tables):
        rows = len(table.rows)
        cols = len(table.columns) if rows > 0 else 0
        print(f"Table {i}: {rows} rows x {cols} columns")
        
        # Print first row (header) if exists
        if rows > 0:
            header = [cell.text.strip().replace('\n', ' ') for cell in table.rows[0].cells]
            print(f"  Header: {header[:10]}")
            if rows > 1:
                sample = [cell.text.strip().replace('\n', ' ') for cell in table.rows[1].cells]
                print(f"  Sample Row 1: {sample[:10]}")
            if rows > 2:
                sample2 = [cell.text.strip().replace('\n', ' ') for cell in table.rows[2].cells]
                print(f"  Sample Row 2: {sample2[:10]}")
        print("-" * 50)

if __name__ == '__main__':
    inspect_doc()
