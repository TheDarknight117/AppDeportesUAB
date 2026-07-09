import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def extract_p25_p42():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    print("=== PARAGRAPHS 25 TO 42 ===")
    for idx in range(25, min(43, len(doc.paragraphs))):
        print(f"P{idx}: {doc.paragraphs[idx].text.strip()}")

if __name__ == '__main__':
    extract_p25_p42()
