import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def print_paragraphs():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    print("=== PARAGRAPHS 0 TO 45 ===")
    for idx in range(min(46, len(doc.paragraphs))):
        p = doc.paragraphs[idx]
        text = p.text.strip()
        print(f"P{idx}: {text}")

if __name__ == '__main__':
    print_paragraphs()
