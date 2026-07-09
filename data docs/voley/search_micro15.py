import docx
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

def search_15():
    path = r"Z:\AppDeportes\data docs\voley\ACTIVIDAD E.P.F.ESPECIFICA VOLEIBOL MINIS MICROCILO PREPARACIÓN ESPECIFICA.docx"
    doc = docx.Document(path)
    
    print("=== PARAGRAPHS 15 TO 35 ===")
    for idx in range(10, min(40, len(doc.paragraphs))):
        print(f"P{idx}: {doc.paragraphs[idx].text.strip()}")
        
if __name__ == '__main__':
    search_15()
