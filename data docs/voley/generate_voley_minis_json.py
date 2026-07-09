import json
import os
import re

def parse_extracted_activities():
    txt_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_minis_activities.txt"
    if not os.path.exists(txt_path):
        print(f"Error: {txt_path} not found!")
        return {}
        
    with open(txt_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    micros = {}
    current_micro_num = None
    current_content = ""
    current_objective = ""
    current_activities = []
    
    # Simple state machine to parse the file
    for line in lines:
        line_strip = line.strip()
        if not line_strip:
            continue
            
        # Match >>> MICROCICLO X <<< or >>> MICRO X <<<
        micro_match = re.search(r'>>>\s*(?:MICROCICLO|MICRO)\s+(\d+)', line_strip, re.IGNORECASE)
        if micro_match:
            # Save previous micro before starting new one
            if current_micro_num is not None:
                micros[current_micro_num] = {
                    "content": current_content,
                    "objective": current_objective,
                    "activities": current_activities
                }
            current_micro_num = int(micro_match.group(1))
            current_content = ""
            current_objective = ""
            current_activities = []
            continue
            
        if current_micro_num is not None:
            if line_strip.lower().startswith("contenido:"):
                current_content = line_strip[10:].strip()
            elif line_strip.lower().startswith("objetivo:"):
                current_objective = line_strip[9:].strip()
            elif line_strip.startswith("Row "):
                # Parse Row X: ['Activity text', 'Video URL']
                # Using a safe eval or regex
                row_match = re.match(r"Row\s+(\d+):\s*\[(.*)\]", line_strip)
                if row_match:
                    row_idx = int(row_match.group(1))
                    if row_idx == 0:
                        continue # Skip header row
                    content_parts_str = row_match.group(2)
                    # Let's split by comma but taking care of quotes
                    # We can use json.loads to parse it safely by replacing single quotes with double quotes
                    # Or a simpler regex since it's formatted as: 'text', 'url' or 'text', ''
                    parts = re.findall(r"'(.*?)'", content_parts_str)
                    if not parts:
                        parts = re.findall(r'"(.*?)"', content_parts_str)
                        
                    if len(parts) >= 1:
                        act_text = parts[0]
                        act_video = parts[1] if len(parts) > 1 else ""
                        
                        # Sometimes parts are separated and cleaned
                        # Let's extract capacity from act_text
                        # For example: "Desplazamientos rápidos: P.O. Ondas... "
                        # We split by first colon or keep as is
                        cap = "Fundamentos"
                        act_name = act_text.split(":")[0].strip() if ":" in act_text else "Actividad"
                        
                        # Let's clean the name and try to extract capacity
                        cap_match = re.search(r'Capacidad:\s*([A-Za-z0-9áéíóúÁÉÍÓÚñÑ\s]+)', act_text, re.IGNORECASE)
                        if cap_match:
                            cap = cap_match.group(1).strip()
                            
                        # Dosificacion
                        dosif = "Según dosificación general de la sesión"
                        dosif_match = re.search(r'Dosif(?:icación)?:\s*([A-Za-z0-9áéíóúÁÉÍÓÚñÑ\s\.\·\-\,]+)', act_text, re.IGNORECASE)
                        if dosif_match:
                            dosif = dosif_match.group(1).strip()
                            
                        current_activities.append({
                            "id_in_micro": row_idx,
                            "raw_text": act_text,
                            "name": act_name,
                            "capacity": cap,
                            "dosificacion": dosif,
                            "video": act_video
                        })
                        
    # Save the last micro
    if current_micro_num is not None:
        micros[current_micro_num] = {
            "content": current_content,
            "objective": current_objective,
            "activities": current_activities
        }
        
    return micros

def build_voley_minis_macro():
    parsed_acts = parse_extracted_activities()
    print(f"Parsed activities for {len(parsed_acts)} microcycles.")
    
    # 22 weeks configuration
    # Micro 1 (Tables 0-4): Total=270' | {'Fisica': 81, 'Tecnica': 95, 'Tactica': 40, 'Teorica': 27, 'Psicologica': 27}
    # ...
    weekly_breakdowns = [
        (270, 81, 95, 40, 27, 27, "ENTRANTE", "O", "1 - 7", "Marzo"),
        (270, 95, 108, 40, 14, 13, "ENTRANTE", "O", "8 - 14", "Marzo"),
        (270, 81, 95, 40, 27, 27, "ENTRANTE", "O", "15 - 21", "Marzo"),
        
        (324, 95, 94, 54, 14, 67, "DESARROLLADOR", "O", "22 - 28", "Marzo"),
        (270, 108, 108, 27, 14, 13, "DESARROLLADOR", "O", "29 - 4", "Abril"),
        (270, 122, 94, 27, 14, 13, "DESARROLLADOR", "O", "5 - 11", "Abril"),
        (270, 95, 81, 40, 27, 27, "DESARROLLADOR", "R", "12 - 18", "Abril"),
        
        (270, 81, 95, 40, 27, 27, "ESTABILIZADOR", "O", "19 - 25", "Abril"),
        (270, 81, 108, 54, 13, 14, "ESTABILIZADOR", "O", "26 - 2", "Mayo"),
        (342, 95, 180, 67, 0, 0, "ESTABILIZADOR", "O", "3 - 9", "Mayo"),
        (270, 81, 95, 54, 27, 13, "ESTABILIZADOR", "R", "10 - 16", "Mayo"),
        
        (270, 67, 81, 68, 27, 27, "CONTROL", "O", "17 - 23", "Mayo"),
        (270, 67, 81, 95, 13, 14, "CONTROL", "O", "24 - 30", "Mayo"),
        (270, 67, 95, 108, 0, 0, "CONTROL", "O", "31 - 6", "Junio"),
        (270, 67, 81, 95, 14, 13, "CONTROL", "R", "7 - 13", "Junio"),
        
        (270, 67, 68, 95, 27, 13, "PRECOMPETITIVO", "O", "14 - 20", "Junio"),
        (270, 67, 68, 95, 13, 27, "PRECOMPETITIVO", "R", "21 - 27", "Junio"),
        (270, 67, 81, 108, 14, 0, "PRECOMPETITIVO", "A", "28 - 4", "Julio"),
        (284, 68, 81, 121, 14, 0, "PRECOMPETITIVO", "O", "5 - 11", "Julio"),
        (270, 54, 95, 121, 0, 0, "PRECOMPETITIVO", "A", "12 - 18", "Julio"),
        (270, 54, 81, 108, 13, 14, "PRECOMPETITIVO", "A", "19 - 25", "Julio"),
        (270, 54, 67, 95, 27, 27, "PRECOMPETITIVO", "R", "26 - 1", "Agosto")
    ]
    
    weeks_data = []
    
    for idx, (total, fis, tec, tac, teo, psi, meso, m_type, date_str, month_str) in enumerate(weekly_breakdowns):
        w_num = idx + 1
        stage = "E.P.F. GENERAL" if w_num <= 11 else "E.P.F. ESPECIFICA"
        
        # Calculate dosage breakdown
        week_dose = {
            "fisica": {"percent": fis/total, "minutos": fis},
            "tecnica": {"percent": tec/total, "minutos": tec},
            "tactica": {"percent": tac/total, "minutos": tac},
            "teorica": {"percent": teo/total, "minutos": teo},
            "psicologica": {"percent": psi/total, "minutos": psi}
        }
        
        # Construct sessions
        # We split the 9 activities into 3 sessions (Lunes, Martes, Viernes)
        # We look up parsed activities for this week.
        # If week is 15, we copy activities of week 14.
        # If week is 21 or 22, we copy activities of week 20.
        lookup_w = w_num
        if w_num == 15:
            lookup_w = 14
        elif w_num in [21, 22]:
            lookup_w = 20
            
        w_info = parsed_acts.get(lookup_w, {
            "objective": "Desarrollar las capacidades físicas y técnicas básicas del voleibol.",
            "activities": []
        })
        
        acts = w_info["activities"]
        
        # Split activities into 3 sessions (typically 9 activities total, 3 per session)
        session_names = ["Sesión 1: Lunes", "Sesión 2: Martes", "Sesión 3: Viernes"]
        w_sessions = []
        
        for s_idx in range(3):
            # Activities for this session
            s_acts = []
            start_idx = s_idx * 3
            end_idx = min(start_idx + 3, len(acts))
            
            for a_offset in range(start_idx, end_idx):
                a = acts[a_offset]
                # Clean up name: remove index numbers (like '1. ', '2. ', '10. ', etc.)
                clean_name = re.sub(r'^\d+\.\s*', '', a["name"]).strip()
                s_acts.append({
                    "id": f"act-{w_num}-{s_idx+1}-{a['id_in_micro']}",
                    "nombre": clean_name,
                    "capacidad": a["capacity"],
                    "descripcion": a["raw_text"],
                    "dosificacion": a["dosificacion"],
                    "video": a["video"]
                })
                
            # If no activities parsed (e.g. if acts was empty or we run out), add a default placeholder
            if not s_acts:
                s_acts.append({
                    "id": f"act-{w_num}-{s_idx+1}-default",
                    "nombre": "Entrenamiento de Fundamentos",
                    "capacidad": "Técnica / Física",
                    "descripcion": "Desarrollo y práctica de los fundamentos de voleibol de la semana.",
                    "dosificacion": "Duración: 30 min",
                    "video": ""
                })
                
            w_sessions.append({
                "id": f"sesion-{w_num}-{s_idx+1}",
                "nombre": session_names[s_idx],
                "objetivo": w_info["objective"],
                "materiales": "Balones de mini-voleibol, red de mini-voleibol, platos y conos de colores",
                "procedimientos": "Grupos, parejas o hileras según la actividad",
                "metodo": "Entrenamiento explicativo y demostrativo",
                "dosificacion": f"Tiempo: {total // 3} min por sesión",
                "actividades": s_acts
            })
            
        week_obj = {
            "semana": w_num,
            "etapa": stage,
            "mesociclo": meso,
            "mes": month_str,
            "microcicloTipo": m_type,
            "fechas": date_str,
            "sesiones": 3,
            "tiempo": total,
            "tiempoMesociclo": "810" if meso == "ENTRANTE" else ("1134" if meso == "DESARROLLADOR" else ("1152" if meso == "ESTABILIZADOR" else ("1080" if meso == "CONTROL" else "1908"))),
            "dosificacion": week_dose,
            "mesocicloDetalle": {}, # Simple template
            "sesionesDetalle": w_sessions
        }
        weeks_data.append(week_obj)
        
    return weeks_data

def inject_voley_minis():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    
    # 1. Read existing json
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    # 2. Find voleibol discipline
    voley_discipline = None
    for d in data["disciplinas"]:
        if d["id"] == "voleibol":
            voley_discipline = d
            break
            
    if not voley_discipline:
        print("Error: Voleibol discipline not found!")
        return
        
    # 3. Find cat-voleibol-minis
    minis_category = None
    for cat in voley_discipline.get("categorias", []):
        if cat["id"] == "cat-voleibol-minis":
            minis_category = cat
            break
            
    if not minis_category:
        print("Error: cat-voleibol-minis not found in categories!")
        return
        
    print("Found Minis category. Building and injecting macrocycle...")
    
    # 4. Build Minis weeks
    minis_weeks = build_voley_minis_macro()
    
    minis_macro = {
        "id": "macro-voleibol-minis-1",
        "titulo": "Macrociclo Preparatorio Formativo - Minis",
        "periodo": "PREPARATORIO",
        "descripcion": "Planificación de 22 semanas enfocada en el perfeccionamiento de los fundamentos técnicos y tácticos en la categoría Minis Oro (12 años).",
        "objetivos": [
            "OBJETIVO: Desarrollar las capacidades físicas y técnicas básicas del voleibol, en los niños de la categoría Minis Oro, mediante el entrenamiento planificado del macrociclo, para consolidar el proceso de iniciación deportiva y asegurar una correcta ejecución de los fundamentos biomecánicos y motrices."
        ],
        "duracion": "22 semanas (Marzo - Agosto)",
        "metodologia": "Formativo-progresivo con bases técnicas, agilidad y táctica defensiva en W",
        "observaciones": "Ajustado al desarrollo biomecánico de 12 años con voleo, recepción y ataque.",
        "semanas": minis_weeks
    }
    
    minis_category["macrociclos"] = [minis_macro]
    
    # 5. Save back to json
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print(f"Voleibol Minis injected successfully in {json_path}!")

if __name__ == '__main__':
    inject_voley_minis()
