import docx
import sys
import os
import re

sys.stdout.reconfigure(encoding='utf-8')

def extract_clean_minis():
    folder = r"Z:\AppDeportes\data docs\voley"
    output_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_minis_activities.txt"
    
    with open(output_path, 'w', encoding='utf-8') as outfile:
        # 1. EPF General doc
        gen_path = os.path.join(folder, "ACTIVIDADES E.P.F.GENERAL VOLEIBOL MINIS MICROCICLO.docx")
        doc_gen = docx.Document(gen_path)
        outfile.write("="*80 + "\n")
        outfile.write("FILE: ACTIVIDADES E.P.F.GENERAL VOLEIBOL MINIS MICROCICLO.docx\n")
        outfile.write("="*80 + "\n\n")
        
        current_micro = ""
        current_obj = ""
        
        body_gen = doc_gen.element.body
        t_idx = 0
        p_idx = 0
        
        for child in body_gen:
            tag = child.tag
            if tag.endswith('p'):
                p = doc_gen.paragraphs[p_idx]
                p_idx += 1
                text = p.text.strip()
                if text:
                    if re.search(r'microciclo\s+\d+|micro\s+\d+', text, re.IGNORECASE):
                        current_micro = text
                        outfile.write(f"\n>>> {text} <<<\n")
                    elif text.lower().startswith("contenido:") or text.lower().startswith("objetivo:"):
                        outfile.write(f"  {text}\n")
            elif tag.endswith('tbl'):
                table = doc_gen.tables[t_idx]
                t_idx += 1
                outfile.write(f"  [Table {t_idx-1}]: {len(table.rows)} rows x {len(table.columns)} cols\n")
                for r_idx, row in enumerate(table.rows):
                    cells_text = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
                    dedup = []
                    for c in cells_text:
                        if not dedup or dedup[-1] != c:
                            dedup.append(c)
                    outfile.write(f"    Row {r_idx}: {dedup}\n")
                    
        # 2. EPF Specific doc
        esp_path = os.path.join(folder, "ACTIVIDAD E.P.F.ESPECIFICA VOLEIBOL MINIS MICROCILO PREPARACIÓN ESPECIFICA.docx")
        doc_esp = docx.Document(esp_path)
        outfile.write("\n\n" + "="*80 + "\n")
        outfile.write("FILE: ACTIVIDAD E.P.F.ESPECIFICA VOLEIBOL MINIS MICROCILO PREPARACIÓN ESPECIFICA.docx\n")
        outfile.write("="*80 + "\n\n")
        
        t_idx = 0
        p_idx = 0
        body_esp = doc_esp.element.body
        
        for child in body_esp:
            tag = child.tag
            if tag.endswith('p'):
                p = doc_esp.paragraphs[p_idx]
                p_idx += 1
                text = p.text.strip()
                if text:
                    if re.search(r'microciclo\s+\d+|micro\s+\d+', text, re.IGNORECASE):
                        outfile.write(f"\n>>> {text} <<<\n")
                    elif text.lower().startswith("contenido:") or text.lower().startswith("objetivo:"):
                        outfile.write(f"  {text}\n")
            elif tag.endswith('tbl'):
                table = doc_esp.tables[t_idx]
                t_idx += 1
                outfile.write(f"  [Table {t_idx-1}]: {len(table.rows)} rows x {len(table.columns)} cols\n")
                for r_idx, row in enumerate(table.rows):
                    cells_text = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
                    dedup = []
                    for c in cells_text:
                        if not dedup or dedup[-1] != c:
                            dedup.append(c)
                    outfile.write(f"    Row {r_idx}: {dedup}\n")
                    
    print(f"Extraction completed! Output written to {output_path}")

if __name__ == '__main__':
    extract_clean_minis()
