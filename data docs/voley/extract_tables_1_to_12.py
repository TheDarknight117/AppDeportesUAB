import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_tables_1_to_12():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    for t_idx in range(1, 13):
        table = doc.tables[t_idx]
        print(f"\n================ TABLE {t_idx} ================")
        for r_idx, row in enumerate(table.rows):
            cells_text = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
            deduped = []
            for val in cells_text:
                if not deduped or deduped[-1] != val:
                    deduped.append(val)
            print(f"Row {r_idx}: {deduped}")

if __name__ == '__main__':
    extract_tables_1_to_12()
