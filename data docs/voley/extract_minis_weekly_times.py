import docx
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

def extract_weekly_times():
    filepath = r"Z:\AppDeportes\data docs\voley\MICROCICLOS VOLEIBOL MINIS 7MO.B (1).docx"
    doc = docx.Document(filepath)
    
    # In this file, there are 110 tables in total.
    # Every 5 tables represent one microcycle (Physical, Technical, Tactical, Theoretical, Psychological).
    # Let's verify this by printing the total minutes of each set of 5 tables!
    
    num_tables = len(doc.tables)
    print(f"Total tables: {num_tables}")
    
    micro_idx = 1
    for i in range(0, num_tables, 5):
        if i + 4 >= num_tables:
            break
            
        # Get the total minutes column from Row 1 of each of the 5 tables
        micro_total = 0
        categories = ["Fisica", "Tecnica", "Tactica", "Teorica", "Psicologica"]
        cat_mins = {}
        
        for c_offset in range(5):
            t = doc.tables[i + c_offset]
            # Check row 1
            if len(t.rows) > 1:
                row1 = t.rows[1]
                # The last cell is usually TOTAL
                total_text = row1.cells[-1].text.strip()
                # Find number in total_text
                num_match = re.search(r'\d+', total_text)
                mins = int(num_match.group()) if num_match else 0
                micro_total += mins
                cat_mins[categories[c_offset]] = mins
                
        print(f"Micro {micro_idx} (Tables {i}-{i+4}): Total={micro_total}' | {cat_mins}")
        micro_idx += 1

if __name__ == '__main__':
    extract_weekly_times()
