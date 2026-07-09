import docx
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_structure():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    output_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_structure.txt"
    
    doc = docx.Document(filepath)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"DOCUMENT STRUCTURE FOR {os.path.basename(filepath)}\n")
        f.write("="*80 + "\n\n")
        
        f.write("--- PARAGRAPHS ---\n")
        for i, p in enumerate(doc.paragraphs):
            text = p.text.strip()
            if text:
                f.write(f"P{i}: {text}\n")
        f.write("\n" + "="*80 + "\n\n")
        
        f.write("--- TABLES ---\n")
        for t_idx, table in enumerate(doc.tables):
            rows = len(table.rows)
            cols = len(table.columns) if rows > 0 else 0
            f.write(f"\nTABLE {t_idx} ({rows} rows x {cols} cols):\n")
            f.write("-" * 40 + "\n")
            
            # Print all rows
            for r_idx, row in enumerate(table.rows):
                cells_text = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
                # Sometimes a row can have merged cells resulting in fewer distinct values.
                # We deduplicate consecutive identical strings if they represent merged cells
                deduped = []
                for val in cells_text:
                    if not deduped or deduped[-1] != val:
                        deduped.append(val)
                f.write(f"  Row {r_idx}: {deduped}\n")
            f.write("-" * 80 + "\n")
            
    print(f"Structure extracted successfully to {output_path}")

if __name__ == '__main__':
    extract_structure()
