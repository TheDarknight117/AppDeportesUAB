import docx
import sys
import json
import re

sys.stdout.reconfigure(encoding='utf-8')

def extract_detailed_sessions():
    filepath = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    doc = docx.Document(filepath)
    
    # We will search for weeks 1 to 4 details in text
    weeks = {}
    current_week = None
    current_session = None
    
    # Let's map Table index to Week/Session
    # Based on our ordered elements script:
    # Table 0: under Semana 1 (seems general)
    # Table 1: Week 1, Session 1
    # Table 2: Week 1, Session 2
    # Table 3: Week 1, Session 3
    # Table 4: Week 2, Session 1
    # Table 5: Week 2, Session 2
    # Table 6: Week 2, Session 3
    # Table 7: Week 3, Session 1
    # Table 8: Week 3, Session 2
    # Table 9: Week 3, Session 3
    # Table 10: Week 4, Session 1
    # Table 11: Week 4, Session 2
    # Table 12: Week 4, Session 3
    # Table 13: general activities?
    # Table 14: week-by-week activities 1-6
    
    table_sessions = [
        # (table_idx, week_num, session_num, session_name)
        (1, 1, 1, "Desarrollo de las Capacidades Motrices"),
        (2, 1, 2, "Desarrollo de las Capacidades Físicas"),
        (3, 1, 3, "Desarrollo de las Capacidades Técnicas"),
        (4, 2, 1, "Desarrollo de las Capacidades Motrices"),
        (5, 2, 2, "Desarrollo de las Capacidades Físicas"),
        (6, 2, 3, "Desarrollo de las Capacidades Técnicas"),
        (7, 3, 1, "Desarrollo de las Capacidades Motrices"),
        (8, 3, 2, "Desarrollo de las Capacidades Físicas"),
        (9, 3, 3, "Desarrollo de las Capacidades Técnicas"),
        (10, 4, 1, "Desarrollo de las Capacidades Motrices"),
        (11, 4, 2, "Desarrollo de las Capacidades Físicas"),
        (12, 4, 3, "Desarrollo de las Capacidades Técnicas y Tácticas"),
    ]
    
    # We will also extract text metadata (Objective, Materials, etc.) around the tables
    # Let's find paragraphs adjacent to the tables
    # Since doc.tables contains tables, let's find their indexes in the ordered elements
    # and extract the metadata!
    body = doc.element.body
    
    elements = []
    for child in body:
        tag = child.tag
        if tag.endswith('p'):
            elements.append(('p', child))
        elif tag.endswith('tbl'):
            elements.append(('tbl', child))
            
    # Let's match paragraphs and tables to get metadata
    t_idx = 0
    p_idx = 0
    
    session_metadata = {}
    
    for item_type, elem in elements:
        if item_type == 'p':
            p = doc.paragraphs[p_idx]
            p_idx += 1
            text = p.text.strip()
            # If it defines a session, let's keep it
            if re.search(r'SESIÓN\s+\d+', text, re.IGNORECASE):
                current_session = text
                session_metadata[current_session] = {
                    "title": text,
                    "objective": "",
                    "materials": "",
                    "procedures": "",
                    "methods": "",
                    "dosage": ""
                }
            elif current_session:
                if text.lower().startswith("objetivo:"):
                    session_metadata[current_session]["objective"] = text[9:].strip()
                elif text.lower().startswith("medio materiales") or text.lower().startswith("material"):
                    session_metadata[current_session]["materials"] = text
                elif text.lower().startswith("procedimientos organizativos") or text.lower().startswith("p.o."):
                    session_metadata[current_session]["procedures"] = text
                elif text.lower().startswith("métodos:") or text.lower().startswith("médoto:") or text.lower().startswith("método:"):
                    session_metadata[current_session]["methods"] = text
                elif text.lower().startswith("dosificación:"):
                    session_metadata[current_session]["dosage"] = text
        elif item_type == 'tbl':
            table = doc.tables[t_idx]
            t_idx += 1
            
    # Now let's print metadata for confirmation
    print("=== EXTRACTED SESSION METADATA ===")
    for k, v in session_metadata.items():
        print(f"Session: {k}")
        print(f"  Objective: {v['objective']}")
        print(f"  Dosage: {v['dosage']}")
        
if __name__ == '__main__':
    extract_detailed_sessions()
