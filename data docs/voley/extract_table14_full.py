import docx
import sys

def extract_table14_full():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    output_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_table14_full.txt"
    
    doc = docx.Document(filepath)
    if len(doc.tables) <= 14:
        print("Table 14 not found!")
        return
        
    table = doc.tables[14]
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"FULL DETAILS OF TABLE 14 (WEEKLY ACTIVITIES)\n")
        f.write("="*80 + "\n\n")
        
        for r_idx, row in enumerate(table.rows):
            f.write(f"ROW {r_idx}:\n")
            f.write("-" * 40 + "\n")
            for c_idx, cell in enumerate(row.cells):
                text = cell.text.strip()
                f.write(f"  Col {c_idx}:\n{text}\n\n")
            f.write("="*80 + "\n\n")
            
    print(f"Table 14 written to {output_path}")

if __name__ == '__main__':
    extract_table14_full()
