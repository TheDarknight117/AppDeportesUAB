import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_end():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    print("=== PARAGRAPHS 103 TO 128 ===")
    for idx in range(103, min(129, len(doc.paragraphs))):
        print(f"P{idx}: {doc.paragraphs[idx].text.strip()}")

if __name__ == '__main__':
    extract_end()
