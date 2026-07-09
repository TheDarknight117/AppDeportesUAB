import docx
import sys
import os
import re

sys.stdout.reconfigure(encoding='utf-8')

def extract_names():
    folder = r"Z:\AppDeportes\data docs\voley"
    
    # 1. EPF General doc
    gen_path = os.path.join(folder, "ACTIVIDADES E.P.F.GENERAL VOLEIBOL MINIS MICROCICLO.docx")
    doc_gen = docx.Document(gen_path)
    print("=== GENERAL DOC MICRO HEADERS ===")
    for idx, p in enumerate(doc_gen.paragraphs):
        text = p.text.strip()
        if re.search(r'\bmicro\b', text, re.IGNORECASE):
            print(f"P{idx}: {text}")
            
    # 2. EPF Specific doc
    esp_path = os.path.join(folder, "ACTIVIDAD E.P.F.ESPECIFICA VOLEIBOL MINIS MICROCILO PREPARACIÓN ESPECIFICA.docx")
    doc_esp = docx.Document(esp_path)
    print("\n=== SPECIFIC DOC MICRO HEADERS ===")
    for idx, p in enumerate(doc_esp.paragraphs):
        text = p.text.strip()
        if re.search(r'\bmicro\b', text, re.IGNORECASE):
            print(f"P{idx}: {text}")

if __name__ == '__main__':
    extract_names()
