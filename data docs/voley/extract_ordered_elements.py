import docx
import sys
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf-8')

def extract_ordered_elements():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    # We iterate over the body children
    body = doc.element.body
    
    t_idx = 0
    p_idx = 0
    
    print("=== ORDERED DOCUMENT ELEMENTS ===")
    
    for child in body:
        # Check tag name
        tag = child.tag
        if tag.endswith('p'):
            # This is a paragraph
            p = doc.paragraphs[p_idx]
            p_idx += 1
            text = p.text.strip()
            if text:
                print(f"[Paragraph {p_idx-1}] {text[:100]}")
        elif tag.endswith('tbl'):
            # This is a table
            table = doc.tables[t_idx]
            t_idx += 1
            rows = len(table.rows)
            cols = len(table.columns) if rows > 0 else 0
            first_cell = ""
            if rows > 0 and len(table.rows[0].cells) > 0:
                first_cell = table.rows[0].cells[0].text.strip().replace('\n', ' ')
            print(f"[Table {t_idx-1}] {rows} rows x {cols} cols | First cell: '{first_cell[:80]}'")

if __name__ == '__main__':
    extract_ordered_elements()
