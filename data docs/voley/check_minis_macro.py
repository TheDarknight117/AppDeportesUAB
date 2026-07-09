import docx
import os
import sys
import zipfile

sys.stdout.reconfigure(encoding='utf-8')

def check_minis_macro():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL MINIS 7MO.B (1).docx"
    doc = docx.Document(filepath)
    
    print("=== MINIS MACRO PARAGRAPHS ===")
    for i, p in enumerate(doc.paragraphs):
        print(f"P{i}: {p.text.strip()}")
        
    # Check if there are drawing elements in the XML of the paragraphs
    for i, p in enumerate(doc.paragraphs):
        p_xml = p._p.xml
        if 'w:drawing' in p_xml or 'w:graphic' in p_xml:
            print(f"Paragraph {i} contains a drawing/graphic!")
            
    # Check zip files inside docx
    with zipfile.ZipFile(filepath, 'r') as archive:
        media_files = [f for f in archive.namelist() if f.startswith('word/media/')]
        print(f"Media files in Minis Macro zip: {len(media_files)}")
        for mf in media_files[:10]:
            print(f"  - {mf}")

if __name__ == '__main__':
    check_minis_macro()
