import os
import json
import docx
import re
import sys

# Configure stdout to use utf-8 to avoid CP1252 encoding errors in Windows terminal
sys.stdout.reconfigure(encoding='utf-8')

doc_keywords = {
    "Coordinación-Lateralidad motriz": "coordinacion",
    "Velocidad y reacción": "velocidad",
    "Fuerza": "fuerza",
    "Pases y recepción": "pases",
    "Dribling y dominio de balón": "dribbling",
    "Lanzamientos y bandejas": "lanzamientos",
    "Defensa": "defensa",
    "Ocupación de espacios": "espacios",
    "Juegos reducidos": "reducidos",
    "Juegos predeportivos (mini-basquet)": "pre-deportivos"
}

def sanitize_url(url):
    if not url:
        return ""
    # Clean up whitespace and linebreaks
    url = url.replace('\n', '').replace(' ', '').strip()
    
    # Fix common typos in document links
    # e.g., "https snapchat://.com/t/..." -> "https://snapchat.com/t/..."
    if "httpssnapchat://.com" in url:
        url = url.replace("httpssnapchat://.com", "https://snapchat.com")
    elif "snapchat://" in url:
        url = url.replace("httpssnapchat://", "https://snapchat.com")
        
    return url

def is_valid_url(url):
    if not url:
        return False
    # Check if it has a scheme
    return url.startswith("http://") or url.startswith("https://") or "://" in url

def extract_drive_id(url):
    if not url:
        return ""
    match = re.search(r'/file/d/([a-zA-Z0-9_-]+)', url)
    if match:
        return match.group(1)
    match = re.search(r'id=([a-zA-Z0-9_-]+)', url)
    if match:
        return match.group(1)
    return ""

def find_file_by_keyword(folder, keyword):
    keyword = keyword.lower()
    for f in os.listdir(folder):
        f_norm = f.lower().replace('ó', 'o').replace('á', 'a').replace('é', 'e').replace('í', 'i').replace('ú', 'u')
        k_norm = keyword.replace('ó', 'o').replace('á', 'a').replace('é', 'e').replace('í', 'i').replace('ú', 'u')
        if k_norm in f_norm:
            return os.path.join(folder, f)
    return None

def parse_docx_activities(filepath):
    activities_by_session = {}
    if not filepath or not os.path.exists(filepath):
        return activities_by_session
        
    doc = docx.Document(filepath)
    for idx, table in enumerate(doc.tables):
        session_num = idx + 1
        session_key = str(session_num)
        activities_by_session[session_key] = []
        
        # Parse rows, skipping header
        for r_idx, row in enumerate(table.rows[1:]):
            if len(row.cells) < 2:
                continue
            act_text = row.cells[0].text.strip()
            video_raw = row.cells[1].text.strip()
            
            # Clean text (remove smart quotes)
            act_text = act_text.replace('\u201c', '"').replace('\u201d', '"').replace('\u2018', "'").replace('\u2019', "'")
            
            # Sanitize URL
            video_url = sanitize_url(video_raw)
            
            # Check if it's a valid link or just text description
            if not is_valid_url(video_url):
                # If it's just text, append it to the activity description if relevant
                if video_raw and len(video_raw) > 10 and video_raw != act_text:
                    act_text += f"\nDetalle: {video_raw}"
                video_url = ""
                video_id = ""
            else:
                video_id = extract_drive_id(video_url)
            
            if act_text:
                activities_by_session[session_key].append({
                    "descripcion": act_text,
                    "videoUrl": video_url,
                    "videoId": video_id
                })
    return activities_by_session

def inject_activities():
    folder = r"Z:\AppDeportes\data docs"
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    
    # 1. Parse all activities from Word docs
    all_activities = {}
    for component, keyword in doc_keywords.items():
        filepath = find_file_by_keyword(folder, keyword)
        if filepath:
            print(f"Found file for '{component}': {os.path.basename(filepath)}")
            parsed = parse_docx_activities(filepath)
            all_activities[component] = parsed
            print(f"  Parsed {len(parsed)} sessions")
        else:
            print(f"WARNING: No file found for '{component}' with keyword '{keyword}'")
            
    # 2. Load mockData.json
    with open(json_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
        
    # 3. Keep track of cumulative component counts
    component_counts = {comp: 0 for comp in doc_keywords.keys()}
    
    # Find basketball discipline
    basketball = None
    for d in data["disciplinas"]:
        if d["id"] == "baloncesto":
            basketball = d
            break
            
    if not basketball:
        print("Error: Baloncesto not found in mockData.json")
        return
        
    macro = basketball["categorias"][0]["macrociclos"][0]
    semanas = macro["semanas"]
    
    # Iterate through all weeks and days to structure the sessions
    for sem in semanas:
        sessions = sem["microcicloSesiones"]
        for dia in ["L", "M", "V"]:
            new_session_list = []
            for comp_item in sessions[dia]:
                # If comp_item is already a dictionary (from previous runs), get its name
                comp_name = comp_item["nombre"] if isinstance(comp_item, dict) else comp_item
                
                # If it's a component from the Word docs
                if comp_name in doc_keywords:
                    component_counts[comp_name] += 1
                    count = component_counts[comp_name]
                    
                    # Fetch activities for this session
                    comp_activities = all_activities.get(comp_name, {})
                    num_sessions = len(comp_activities)
                    if num_sessions > 0:
                        lookup_key = str(((count - 1) % num_sessions) + 1)
                        acts = comp_activities.get(lookup_key, [])
                    else:
                        acts = []
                        
                    new_session_list.append({
                        "nombre": comp_name,
                        "actividades": acts
                    })
                else:
                    # Psychological or theoretical components with no docx files
                    new_session_list.append({
                        "nombre": comp_name,
                        "actividades": []
                    })
            sessions[dia] = new_session_list
            
    # 4. Save updated mockData.json
    with open(json_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        
    print("Successfully injected sanitized activities and videos into mockData.json.")

if __name__ == '__main__':
    inject_activities()
