import openpyxl
import os
import sys
import re
import json

sys.stdout.reconfigure(encoding='utf-8')

def parse_sub10_activities():
    txt_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\sub10_activities.txt"
    if not os.path.exists(txt_path):
        print(f"Error: {txt_path} not found!")
        return {}
        
    with open(txt_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Split by SECTION
    sections = content.split("SECTION: ")
    micro_activities = {}
    
    for sec in sections:
        if not sec.strip():
            continue
        lines = sec.strip().split("\n")
        header = lines[0]
        
        # Extract micro numbers from header, e.g. "ACTIVIDADES MICROCICLO 13-14" or "ACTIVIDADES MICROCICLO 21"
        micro_nums = [int(n) for n in re.findall(r'\d+', header)]
        if not micro_nums:
            continue
            
        activities = []
        current_video = ""
        current_desc = ""
        
        for line in lines[2:]: # Skip divider
            line_strip = line.strip()
            if not line_strip:
                continue
                
            if line_strip.startswith("Table "):
                # Save previous
                if current_desc:
                    activities.append({
                        "descripcion": current_desc,
                        "video": current_video
                    })
                    current_desc = ""
                # Parse video
                video_match = re.match(r"Table\s+\d+\s+Row\s+\d+\s*\|\s*Video:\s*(.*)", line_strip)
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
            
        # Map to each micro number
        for m_num in micro_nums:
            # If it's a 2-week block like 13-14, we split the list of activities in half!
            if len(micro_nums) == 2:
                mid = len(activities) // 2
                if m_num == micro_nums[0]:
                    micro_activities[m_num] = activities[:mid]
                else:
                    micro_activities[m_num] = activities[mid:]
            else:
                micro_activities[m_num] = activities
                
        print(f"Mapped microcycles {micro_nums}: total activities parsed = {len(activities)}")
        
    return micro_activities

def parse_sub10_hoja3_directions():
    path = r"Z:\AppDeportes\data docs\futboll\MACROCICLO DE FUTBOL-1.xlsx"
    wb = openpyxl.load_workbook(path, data_only=True)
    sheet = wb["Hoja3"]
    
    # We want to map which directions are active for which microcycle
    # There are 26 microcycles
    # Stacking is:
    # Row 4: Micros 1-5 (Cols C, K, S, AA, AI)
    # Row 24: Micros 6-10 (Cols C, K, S, AA, AI)
    # Row 44: Micros 11-15 (Cols C, K, S, AA, AI)
    # Row 64: Micros 16-20 (Cols C, K, S, AA, AI)
    # Row 84: Micros 21-25 (Cols C, K, S, AA, AI)
    # Row 104: Micro 26 (Col C)
    
    col_offsets = [3, 11, 19, 27, 35] # C, K, S, AA, AI
    directions_map = {}
    
    # Grid directions label positions
    # 8: Coordinación, 9: Lateralidad, 10: Velocidad, 11: Flexibilidad
    # 13: Pase + control, 14: Conduccion, 15: Regate
    # 20: Reglas Basicas
    
    labels = {
        8: "Coordinación",
        9: "Lateralidad",
        10: "Velocidad",
        11: "Flexibilidad",
        13: "Pase + control",
        14: "Conduccion",
        15: "Regate",
        20: "Reglas Basicas"
    }
    
    for m in range(1, 27):
        # Determine grid position
        row_group = ((m - 1) // 5) * 20 + 4
        col_idx = (m - 1) % 5
        col = col_offsets[col_idx]
        
        # Dict of active directions per day
        # e.g. "L": ["Coordinación", "Pase + control", "Reglas Basicas"]
        m_dirs = {"L": [], "M": [], "X": [], "J": [], "V": []}
        days_letters = ['L', 'M', 'X', 'J', 'V']
        
        for r_offset in labels.keys():
            r = row_group + (r_offset - 4)
            lbl = labels[r_offset]
            
            for d_idx, d_letter in enumerate(days_letters):
                cell_val = sheet.cell(row=r, column=col + d_idx + 1).value
                if cell_val is not None and str(cell_val).strip().upper() == 'X':
                    m_dirs[d_letter].append(lbl)
                    
        # Since we map to L, M, V in the frontend:
        # Lunes (L) -> L
        # Miércoles (M) -> X
        # Viernes (V) -> V
        directions_map[m] = {
            "L": m_dirs["L"],
            "M": m_dirs["X"],
            "V": m_dirs["V"]
        }
        
    return directions_map

def build_sub10_weeks(parsed_acts, directions_map):
    excel_path = r"Z:\AppDeportes\data docs\futboll\MACROCICLO DE FUTBOL-1.xlsx"
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    sheet = wb["Hoja1"]
    
    weeks = []
    
    current_stage = "E.P.F.G."
    current_meso = "Entrante "
    current_month = "Marzo "
    
    # Default library of activities for Weeks 1 to 12
    default_activities = {
        "Coordinación": [
            "Coordinación en Escalera: Realizar skipping bajo, skipping alto y saltos a dos pies dentro de la escalera de agilidad. 3 series de 3 repeticiones.",
            "Zigzag entre Conos: Desplazamiento lateral rápido y sprint corto rodeando una fila de 6 conos separados por 1.5 metros. 4 series."
        ],
        "Lateralidad": [
            "Desplazamiento Lateral con Toque de Cono: Correr lateralmente tocando con la mano derecha e izquierda los conos colocados a 3 metros a los costados. 3 series.",
            "Saltos Laterales: Saltar de lado sobre una línea o listón bajo con pies juntos, amortiguando la caída. 4 series de 8 saltos."
        ],
        "Velocidad": [
            "Sprint de Reacción: Salidas rápidas de 10 metros desde posición sentada, tendido boca abajo o de espaldas tras señal auditiva. 5 sprints.",
            "Persecución en Parejas: El jugador A sale trotando y a la señal el jugador B intenta tocarlo en una distancia de 15 metros. 4 repeticiones."
        ],
        "Flexibilidad": [
            "Movilidad Articular Activa: Ejercicios de circunducción de brazos, caderas, tobillos y balanceo de piernas en dinámico. 5 minutos.",
            "Estiramientos Dinámicos: Zancadas frontales y laterales suaves, estiramientos de isquiotibiales y cuádriceps controlados. 5 minutos."
        ],
        "Pase + control": [
            "Pase y Control en Parejas: Pases con borde interno y control orientado a una distancia de 5 metros. Trabajar perfil derecho e izquierdo. 5 minutos.",
            "Pared y Devolución: El jugador A pasa a B, B devuelve de primera y A corre a recibir el balón filtrado. 3 series de 10 pases."
        ],
        "Conduccion": [
            "Conducción con Borde Externo: Conducir el balón en línea recta controlándolo con el empeine exterior del pie dominante y no dominante. 3 series de 15m.",
            "Slalom con Balón: Conducir el balón en zigzag entre 6 conos utilizando bordes internos y externos alternadamente. 4 vueltas."
        ],
        "Regate": [
            "Fintas y Engaño: Encarar un cono fijo simulando una finta corporal (amago) y salir rápidamente hacia el perfil contrario. 10 repeticiones.",
            "1 vs 1 en Espacio Reducido: Juego en zona de 8x8m donde el atacante busca superar al defensor con un regate y pasar la línea. 3 minutos por turno."
        ],
        "Reglas Basicas": [
            "Charla Técnica de Reglas: Explicación didáctica sobre saques de banda (con dos manos por encima de la cabeza) y el concepto de falta táctica.",
            "Concepto de Fuera de Juego e Infracciones: Charla sobre el fuera de juego y el uso prohibido de las manos en los jugadores de campo."
        ]
    }
    
    # Counters to cycle defaults
    def_counters = {k: 0 for k in default_activities.keys()}
    
    for col in range(4, 30): # Columns 4 to 29 in Hoja1 correspond to Weeks 1 to 26
        stage_val = sheet.cell(row=5, column=col).value
        if stage_val is not None:
            current_stage = str(stage_val).strip()
            
        meso_val = sheet.cell(row=6, column=col).value
        if meso_val is not None:
            current_meso = str(meso_val).strip()
            
        month_val = sheet.cell(row=7, column=col).value
        if month_val is not None:
            current_month = str(month_val).strip()
            
        date_str = str(sheet.cell(row=8, column=col).value or "").strip()
        # Dates sometimes span row 8 and 9, let's concatenate if row 9 has value
        r9_val = sheet.cell(row=9, column=col).value
        if r9_val is not None:
            date_str += " - " + str(r9_val).strip()
            
        week_num = int(sheet.cell(row=10, column=col).value or (col - 3))
        micro_type = str(sheet.cell(row=11, column=col).value or "O").strip()
        sessions = int(sheet.cell(row=12, column=col).value or 3)
        time_total = int(sheet.cell(row=14, column=col).value or 270)
        
        fis_percent = float(sheet.cell(row=17, column=col).value or 0.0)
        tec_percent = float(sheet.cell(row=19, column=col).value or 0.0)
        tac_percent = float(sheet.cell(row=21, column=col).value or 0.0)
        teo_percent = float(sheet.cell(row=23, column=col).value or 0.0)
        
        week_dose = {
            "fisica": {"percent": fis_percent, "minutos": fis_percent * time_total},
            "tecnica": {"percent": tec_percent, "minutos": tec_percent * time_total},
            "tactica": {"percent": tac_percent, "minutos": tac_percent * time_total},
            "teorica": {"percent": teo_percent, "minutos": teo_percent * time_total},
            "psicologica": {"percent": 0.0, "minutos": 0}
        }
        
        # Build sessions
        w_sesiones = {
            "L": [{
                "nombre": "Sesión Lunes: Preparación Física y Técnica General",
                "actividades": []
            }],
            "M": [{
                "nombre": "Sesión Miércoles: Desarrollo Técnico y Coordinación",
                "actividades": []
            }],
            "V": [{
                "nombre": "Sesión Viernes: Integración Técnica y Conceptos",
                "actividades": []
            }]
        }
        
        # If we have parsed activities in docx (weeks 13 to 26)
        if week_num in parsed_acts and parsed_acts[week_num]:
            acts = parsed_acts[week_num]
            # Distribute them: L (first 2), M (next 1), V (next 1 or more)
            # Make sure we have at least some activities
            day_acts = {"L": [], "M": [], "V": []}
            
            for a_idx, a in enumerate(acts):
                clean_desc = re.sub(r'^\d+\.\s*', '', a["descripcion"]).strip()
                item = {"descripcion": clean_desc, "videoUrl": a["video"]}
                if a_idx in [0, 1]:
                    day_acts["L"].append(item)
                elif a_idx == 2:
                    day_acts["M"].append(item)
                else:
                    day_acts["V"].append(item)
                    
            # Check empty and fill
            for d in ['L', 'M', 'V']:
                if not day_acts[d]:
                    # Fallback to defaults or copy first
                    day_acts[d].append({
                        "descripcion": "Ejercicios de conducción de balón y pase continuo en parejas.",
                        "videoUrl": ""
                    })
                    
            w_sesiones["L"][0]["actividades"] = day_acts["L"]
            w_sesiones["M"][0]["actividades"] = day_acts["M"]
            w_sesiones["V"][0]["actividades"] = day_acts["V"]
            
        else:
            # We construct from active directions in grid (Weeks 1 to 12)
            dirs = directions_map.get(week_num, {"L": [], "M": [], "V": []})
            
            for d in ['L', 'M', 'V']:
                d_dirs = dirs[d]
                s_acts = []
                for direc in d_dirs:
                    if direc in default_activities:
                        act_list = default_activities[direc]
                        c_idx = def_counters[direc]
                        act_desc = act_list[c_idx % len(act_list)]
                        def_counters[direc] += 1
                        
                        s_acts.append({
                            "descripcion": act_desc,
                            "videoUrl": "" # Default has no videos in docx
                        })
                # If no active directions, put a generic one
                if not s_acts:
                    s_acts.append({
                        "descripcion": "Entrenamiento de familiarización con el balón: conducción y pases.",
                        "videoUrl": ""
                    })
                w_sesiones[d][0]["actividades"] = s_acts
                
        week_obj = {
            "semana": week_num,
            "etapa": current_stage,
            "mesociclo": current_meso,
            "mes": current_month,
            "microcicloTipo": micro_type,
            "fechas": date_str,
            "sesiones": sessions,
            "tiempo": time_total,
            "tiempoMesociclo": "540" if current_meso == "Entrante " else ("1890" if current_meso == " Desarrollador " else ("1620" if current_meso == "Estabilizador " else ("1080" if current_meso == "Control " else "1620"))),
            "dosificacion": week_dose,
            "mesocicloDetalle": {},
            "microcicloSesiones": w_sesiones
        }
        weeks.append(week_obj)
        
    return weeks

def generate_sub10_json():
    print("Parsing activities...")
    parsed_acts = parse_sub10_activities()
    print("Parsing microcycle directions grid...")
    directions_map = parse_sub10_hoja3_directions()
    print("Building weeks...")
    weeks = build_sub10_weeks(parsed_acts, directions_map)
    
    # Save a temporary json for verification
    out_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\futbol_sub10.json"
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(weeks, f, indent=2, ensure_ascii=False)
    print(f"Generated Sub 10 JSON with {len(weeks)} weeks at {out_path}")

if __name__ == '__main__':
    generate_sub10_json()
