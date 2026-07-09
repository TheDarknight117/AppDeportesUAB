import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_table13():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    if len(doc.tables) > 13:
        table = doc.tables[13]
        print(f"Table 13: {len(table.rows)} rows x {len(table.columns)} columns")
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
    extract_table13()
