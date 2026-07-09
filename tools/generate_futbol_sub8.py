import re
import json
import os

def parse_sub8_activities():
    txt_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\sub8_activities.txt"
    if not os.path.exists(txt_path):
        print(f"Error: {txt_path} not found!")
        return {}
        
    with open(txt_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    weeks = content.split("WEEK ")
    weeks_acts = {}
    
    for w in weeks:
        if not w.strip():
            continue
        lines = w.strip().split("\n")
        header = lines[0] # e.g. "1 (Table 10)"
        w_num_match = re.match(r'^(\d+)', header)
        if not w_num_match:
            continue
        w_num = int(w_num_match.group(1))
        
        activities = []
        current_video = ""
        current_desc = ""
        
        for line in lines[2:]:
            line_strip = line.strip()
            if not line_strip:
                continue
                
            if line_strip.startswith("Activity "):
                # Save previous
                if current_desc:
                    activities.append({
                        "descripcion": current_desc,
                        "video": current_video
                    })
                    current_desc = ""
                # Parse video
                video_match = re.match(r"Activity\s+\d+\s*\|\s*Video:\s*(.*)", line_strip)
                current_video = video_match.group(1).strip() if video_match else ""
            elif line_strip.startswith("Desc:"):
                current_desc = line_strip[5:].strip()
            else:
                if current_desc:
                    current_desc += " " + line_strip
                    
        if current_desc:
            activities.append({
                "descripcion": current_desc,
                "video": current_video
            })
            
        weeks_acts[w_num] = activities
        
    print(f"Parsed {len(weeks_acts)} weeks of activities.")
    return weeks_acts

def build_sub8_weeks(weeks_acts):
    # 26 weeks configuration
    weekly_breakdowns = [
        # total, fis, tec, tac, teo, psi, meso, m_type, date_str, month_str
        # Meso 1 - Entrante (Weeks 1-4)
        (180, 63, 63, 36, 9, 9, "ENTRANTE", "O", "2 - 8", "Marzo"),
        (180, 54, 54, 45, 18, 9, "ENTRANTE", "O", "9 - 15", "Marzo"),
        (180, 63, 63, 36, 9, 9, "ENTRANTE", "O", "16 - 22", "Marzo"),
        (180, 54, 54, 45, 18, 9, "ENTRANTE", "R", "23 - 29", "Marzo"),
        
        # Meso 2 - Desarrollador (Weeks 5-11)
        (270, 94, 94, 54, 13, 13, "DESARROLLADOR", "C", "30 - 5", "Abril"),
        (270, 108, 81, 54, 27, 13, "DESARROLLADOR", "O", "6 - 12", "Abril"),
        (270, 94, 81, 54, 27, 13, "DESARROLLADOR", "O", "13 - 19", "Abril"),
        (270, 81, 81, 67, 27, 13, "DESARROLLADOR", "C", "20 - 26", "Abril"),
        (270, 94, 94, 54, 13, 13, "DESARROLLADOR", "O", "27 - 3", "Mayo"),
        (270, 108, 81, 52, 13, 13, "DESARROLLADOR", "CH", "4 - 10", "Mayo"),
        (270, 81, 94, 67, 13, 13, "DESARROLLADOR", "R", "11 - 17", "Mayo"),
        
        # Meso 3 - Estabilizador (Weeks 12-17)
        (270, 81, 94, 67, 13, 13, "ESTABILIZADOR", "C", "18 - 24", "Mayo"),
        (270, 94, 81, 67, 27, 13, "ESTABILIZADOR", "O", "25 - 31", "Mayo"),
        (270, 81, 94, 40, 27, 27, "ESTABILIZADOR", "O", "1 - 7", "Junio"),
        (270, 81, 81, 40, 27, 27, "ESTABILIZADOR", "O", "8 - 14", "Junio"),
        (270, 94, 81, 54, 27, 13, "ESTABILIZADOR", "CH", "15 - 21", "Junio"),
        (270, 81, 67, 54, 40, 27, "ESTABILIZADOR", "R", "22 - 28", "Junio"),
        
        # Meso 4 - Control (Weeks 18-21)
        (270, 27, 81, 81, 40, 40, "CONTROL", "C", "29 - 5", "Julio"),
        (270, 27, 108, 54, 27, 13, "CONTROL", "O", "6 - 12", "Julio"),
        (270, 40, 94, 81, 27, 27, "CONTROL", "O", "13 - 19", "Julio"),
        (270, 40, 81, 67, 27, 54, "CONTROL", "R", "20 - 26", "Julio"),
        
        # Meso 5 - Precompetitivo (Weeks 22-26)
        (270, 27, 27, 81, 81, 67, "PRECOMPETITIVO", "C", "27 - 2", "Agosto"),
        (270, 27, 27, 67, 81, 67, "PRECOMPETITIVO", "CH", "3 - 9", "Agosto"),
        (270, 40, 40, 81, 67, 67, "PRECOMPETITIVO", "O", "10 - 16", "Agosto"),
        (270, 27, 27, 81, 67, 81, "PRECOMPETITIVO", "CH", "17 - 23", "Agosto"),
        (270, 27, 27, 81, 67, 67, "PRECOMPETITIVO", "R", "24 - 30", "Agosto")
    ]
    
    weeks_data = []
    
    for idx, (total, fis, tec, tac, teo, psi, meso, m_type, date_str, month_str) in enumerate(weekly_breakdowns):
        w_num = idx + 1
        stage = "E.P.F. G." if w_num <= 17 else "E.P.F. E."
        
        week_dose = {
            "fisica": {"percent": fis/total, "minutos": fis},
            "tecnica": {"percent": tec/total, "minutos": tec},
            "tactica": {"percent": tac/total, "minutos": tac},
            "teorica": {"percent": teo/total, "minutos": teo},
            "psicologica": {"percent": psi/total, "minutos": psi}
        }
        
        acts = weeks_acts.get(w_num, [])
        if len(acts) < 9:
            print(f"Warning: Week {w_num} has only {len(acts)} activities!")
            
        day_acts = {"L": [], "M": [], "V": []}
        
        # Split 9 activities: Lunes (1,2,3), Miércoles (4,5,6), Viernes (7,8,9)
        for a_idx, a in enumerate(acts):
            clean_desc = re.sub(r'^(?:ACTIVIDAD\s+\d+|Actividad\s+\d+|1RA|2DA|3RA|1ra|2da|3ra|1RA\.|2DA\.|3RA\.)\s*(?:ACTIVIDAD|ACTIVIADA)?\s*:\s*', '', a["descripcion"]).strip()
            item = {"descripcion": clean_desc, "videoUrl": a["video"]}
            if a_idx in [0, 1, 2]:
                day_acts["L"].append(item)
            elif a_idx in [3, 4, 5]:
                day_acts["M"].append(item)
            else:
                day_acts["V"].append(item)
                
        # Fill defaults if empty
        for d in ['L', 'M', 'V']:
            if not day_acts[d]:
                day_acts[d].append({
                    "descripcion": "Entrenamiento básico de habilidades técnicas y motrices de fútbol Sub 8.",
                    "videoUrl": ""
                })
                
        # Structure microcicloSesiones
        w_sesiones = {
            "L": [{
                "nombre": "Sesión Lunes: Coordinación y Técnica Básica",
                "actividades": day_acts["L"]
            }],
            "M": [{
                "nombre": "Sesión Miércoles: Conducción y Habilidades Motrices",
                "actividades": day_acts["M"]
            }],
            "V": [{
                "nombre": "Sesión Viernes: Integración y Conceptos Tácticos",
                "actividades": day_acts["V"]
            }]
        }
        
        week_obj = {
            "semana": w_num,
            "etapa": stage,
            "mesociclo": meso,
            "mes": month_str,
            "microcicloTipo": m_type,
            "fechas": date_str,
            "sesiones": 3,
            "tiempo": total,
            "tiempoMesociclo": "720" if meso == "ENTRANTE" else ("1890" if meso == "DESARROLLADOR" else ("1620" if meso == "ESTABILIZADOR" else ("1080" if meso == "CONTROL" else "1350"))),
            "dosificacion": week_dose,
            "mesocicloDetalle": {},
            "microcicloSesiones": w_sesiones
        }
        weeks_data.append(week_obj)
        
    return weeks_data

def main():
    print("Parsing activities...")
    weeks_acts = parse_sub8_activities()
    print("Building weeks...")
    weeks = build_sub8_weeks(weeks_acts)
    
    out_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\futbol_sub8.json"
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(weeks, f, indent=2, ensure_ascii=False)
    print(f"Generated Sub 8 JSON at {out_path}")

if __name__ == '__main__':
    main()
