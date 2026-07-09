import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def inspect_tables():
    # 1. Mesociclos file
    meso_path = r"Z:\AppDeportes\data docs\voley\MESOCICLO VOLEIBOL MINIS 7MO (1).docx"
    doc_meso = docx.Document(meso_path)
    print("=== MESOCICLOS FILE TABLES ===")
    for idx in range(min(5, len(doc_meso.tables))):
        table = doc_meso.tables[idx]
        print(f"Table {idx}: {len(table.rows)} rows x {len(table.columns)} columns")
        for r_idx, row in enumerate(table.rows[:3]):
            cells_text = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
            deduped = []
            for val in cells_text:
                if not deduped or deduped[-1] != val:
                    deduped.append(val)
            print(f"  Row {r_idx}: {deduped}")
            
    # 2. Microciclos file
    micro_path = r"Z:\AppDeportes\data docs\voley\MICROCICLOS VOLEIBOL MINIS 7MO.B (1).docx"
    doc_micro = docx.Document(micro_path)
    print("\n=== MICROCICLOS FILE TABLES ===")
    for idx in range(min(5, len(doc_micro.tables))):
        table = doc_micro.tables[idx]
        print(f"Table {idx}: {len(table.rows)} rows x {len(table.columns)} columns")
        for r_idx, row in enumerate(table.rows[:3]):
            cells_text = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
            deduped = []
            for val in cells_text:
                if not deduped or deduped[-1] != val:
                    deduped.append(val)
            print(f"  Row {r_idx}: {deduped}")

if __name__ == '__main__':
    inspect_tables()
