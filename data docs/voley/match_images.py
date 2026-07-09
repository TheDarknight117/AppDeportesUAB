import docx
import sys
from docx.oxml import OxmlElement

sys.stdout.reconfigure(encoding='utf-8')

def find_image_mappings():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    print("=== MAPPING IMAGES IN HEADERS ===")
    
    # Helper to find image files related to paragraph or cell
    def get_image_info(element):
        rids = []
        # Find all blip elements containing r:embed
        for blip in element.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip'):
            embed = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
            if embed:
                rids.append(embed)
        return rids

    # We iterate over paragraphs
    for idx, p in enumerate(doc.paragraphs):
        rids = get_image_info(p._p)
        if rids:
            print(f"Paragraph {idx} ('{p.text.strip()}'):")
            for rid in rids:
                # Find image filename
                part = doc.part.related_parts[rid]
                filename = part.partname.split('/')[-1]
                print(f"  -> Image File: {filename} (RelID: {rid})")

if __name__ == '__main__':
    find_image_mappings()
