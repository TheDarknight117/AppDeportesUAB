import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_meso_weeks():
    filepath = r"Z:\AppDeportes\data docs\voley\MESOCICLO VOLEIBOL MINIS 7MO (1).docx"
    doc = docx.Document(filepath)
    
    first_tables = [0, 5, 10, 15, 20]
    names = ["ENTRANTE", "B.DESARROLLADOR", "B.ESTABLECEDOR", "CONTROL", "PRE-COMPETICION"]
    
    for idx, t_idx in enumerate(first_tables):
        if t_idx < len(doc.tables):
            table = doc.tables[t_idx]
            row0 = [cell.text.strip().replace('\n', ' ') for cell in table.rows[0].cells]
            ded = []
            for c in row0:
                if not ded or ded[-1] != c:
                    ded.append(c)
            print(f"Mesociclo {names[idx]} (Table {t_idx}): Columns = {ded}")

if __name__ == '__main__':
    extract_meso_weeks()
