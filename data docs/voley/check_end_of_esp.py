import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def check_end():
    path = r"Z:\AppDeportes\data docs\voley\ACTIVIDAD E.P.F.ESPECIFICA VOLEIBOL MINIS MICROCILO PREPARACIÓN ESPECIFICA.docx"
    doc = docx.Document(path)
    
    print(f"Total Paragraphs: {len(doc.paragraphs)}")
    print(f"Total Tables: {len(doc.tables)}")
    
    print("\n=== PARAGRAPHS 40 TO END ===")
    for idx in range(40, len(doc.paragraphs)):
        print(f"P{idx}: {doc.paragraphs[idx].text.strip()}")

if __name__ == '__main__':
    check_end()
