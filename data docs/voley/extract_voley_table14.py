import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_table14():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    # We want to print all rows of Table 14 (index 14)
    if len(doc.tables) > 14:
        table = doc.tables[14]
        print(f"Table 14: {len(table.rows)} rows x {len(table.columns)} columns")
        for r_idx, row in enumerate(table.rows):
            cells_text = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
            deduped = []
            for val in cells_text:
                if not deduped or deduped[-1] != val:
                    deduped.append(val)
            print(f"Row {r_idx}: {deduped}")
    else:
        print(f"Only {len(doc.tables)} tables found.")

if __name__ == '__main__':
    extract_table14()
