import docx
import os

def inspect_docx(filename):
    filepath = os.path.join(r"Z:\AppDeportes\data docs", filename)
    doc = docx.Document(filepath)
    print(f"File: {filename}")
    print(f"Number of paragraphs: {len(doc.paragraphs)}")
    print(f"Number of tables: {len(doc.tables)}")
    
    # Print first few paragraphs
    print("\n--- First 10 paragraphs ---")
    for i, p in enumerate(doc.paragraphs[:15]):
        if p.text.strip():
            print(f"P{i}: {p.text.strip()}")
            
    # Print first table
    if doc.tables:
        print("\n--- First table columns ---")
        table = doc.tables[0]
        # Print column headers
        headers = [cell.text.strip() for cell in table.rows[0].cells]
        print(f"Headers: {headers}")
        # Print first 3 rows
        for r_idx, row in enumerate(table.rows[1:4]):
            cells = [cell.text.strip() for cell in row.cells]
            print(f"Row {r_idx}: {cells}")

if __name__ == '__main__':
    inspect_docx("COORDINACION-LATERALIDAD MOTRIZ.docx")
