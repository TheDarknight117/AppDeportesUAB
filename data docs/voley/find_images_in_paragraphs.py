import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

def find_image_locations():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    print("=== SEARCHING IMAGES IN PARAGRAPHS ===")
    for i, p in enumerate(doc.paragraphs):
        # check if paragraph XML has graphic or drawing
        p_xml = p._p.xml
        if 'w:drawing' in p_xml or 'w:graphic' in p_xml:
            print(f"Paragraph {i} contains an image! Text: '{p.text.strip()}'")
            
    print("\n=== SEARCHING IMAGES IN TABLES ===")
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c_idx, cell in enumerate(row.cells):
                cell_xml = cell._tc.xml
                if 'w:drawing' in cell_xml or 'w:graphic' in cell_xml:
                    print(f"Table {t_idx}, Row {r_idx}, Col {c_idx} contains an image!")

if __name__ == '__main__':
    find_image_locations()
