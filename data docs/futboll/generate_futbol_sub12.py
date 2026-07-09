import openpyxl
import os
import sys
import re
import json

sys.stdout.reconfigure(encoding='utf-8')

def parse_sub12_activities():
    txt_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\sub12_activities.txt"
    if not os.path.exists(txt_path):
        print(f"Error: {txt_path} not found!")
        return []
        
    with open(txt_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Split by SESSION
    sessions_raw = content.split("SESSION ")
    sessions = []
    
    for s_raw in sessions_raw:
        if not s_raw.strip():
            continue
        lines = s_raw.strip().split("\n")
        header = lines[0] # e.g. "1 (Table 0)"
        
        activities = []
        current_video = ""
        current_desc = ""
        
        for line in lines[2:]: # Skip divider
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
            
        sessions.append(activities)
        
    print(f"Parsed {len(sessions)} sessions from docx.")
    return sessions

def build_sub12_weeks(sessions_list):
    excel_path = r"Z:\AppDeportes\data docs\futboll\Paralelo B planificacion macro Futbol Sub 12-3.xlsx"
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    sheet = wb["Macrociclo"]
    
    weeks = []
    
    current_stage = "Etapa de preparación física general "
    current_meso = "Entratnte "
    current_month = "Enero "
    
    for col in range(3, 25): # Weeks 1 to 22 correspond to columns 3 to 24 in Macrociclo sheet
        stage_val = sheet.cell(row=6, column=col).value
        if stage_val is not None:
            current_stage = str(stage_val).strip()
            
        meso_val = sheet.cell(row=7, column=col).value
        if meso_val is not None:
            current_meso = str(meso_val).strip()
            
        month_val = sheet.cell(row=8, column=col).value
        if month_val is not None:
            current_month = str(month_val).strip()
            
        date_str = str(sheet.cell(row=11, column=col).value or "").strip()
        week_num = int(sheet.cell(row=10, column=col).value or (col - 2))
        micro_type = str(sheet.cell(row=9, column=col).value or "O").strip()
        sessions_count = int(sheet.cell(row=12, column=col).value or 3)
        time_total = int(sheet.cell(row=14, column=col).value or 270)
        
        fis_percent = float(sheet.cell(row=15, column=col).value or 0.0)
        tec_percent = float(sheet.cell(row=16, column=col).value or 0.0)
        tac_percent = float(sheet.cell(row=17, column=col).value or 0.0)
        teo_percent = float(sheet.cell(row=18, column=col).value or 0.0)
        psi_percent = float(sheet.cell(row=19, column=col).value or 0.0)
        
        week_dose = {
            "fisica": {"percent": fis_percent, "minutos": fis_percent * time_total},
            "tecnica": {"percent": tec_percent, "minutos": tec_percent * time_total},
            "tactica": {"percent": tac_percent, "minutos": tac_percent * time_total},
            "teorica": {"percent": teo_percent, "minutos": teo_percent * time_total},
            "psicologica": {"percent": psi_percent, "minutos": psi_percent * time_total}
        }
        
        # Build sessions for L, M, V
        w_sesiones = {
            "L": [{
                "nombre": "Sesión Lunes: Desarrollo Físico-Técnico",
                "actividades": []
            }],
            "M": [{
                "nombre": "Sesión Miércoles: Coordinación y Táctica Básica",
                "actividades": []
            }],
            "V": [{
                "nombre": "Sesión Viernes: Integración y Competición",
                "actividades": []
            }]
        }
        
        # Week index starts at 0
        w_idx = week_num - 1
        
        # If we have parsed sessions in docx (weeks 1 to 20)
        # Each week has 3 sessions.
        # Week 1 -> sessions_list[0], [1], [2]
        # Week 2 -> sessions_list[3], [4], [5]
        s_offset = w_idx * 3
        
        if s_offset + 2 < len(sessions_list):
            day_keys = ["L", "M", "V"]
            for d_idx, d_key in enumerate(day_keys):
                s_acts = sessions_list[s_offset + d_idx]
                acts_json = []
                for a_idx, a in enumerate(s_acts):
                    clean_desc = re.sub(r'^(?:1RA|2DA|3RA|1ra|2da|3ra|1RA\.|2DA\.|3RA\.)\s*(?:ACTIVIDAD|ACTIVIADA)?\s*', '', a["descripcion"]).strip()
                    acts_json.append({
                        "descripcion": clean_desc,
                        "videoUrl": a["video"]
                    })
                w_sesiones[d_key][0]["actividades"] = acts_json
        else:
            # Recovery weeks (Weeks 21 and 22)
            recovery_activities = {
                "L": [
                    {"descripcion": "Trote Regenerativo y Movilidad: Trote continuo suave en césped, seguido de estiramientos dinámicos generales para la recuperación física.", "videoUrl": ""},
                    {"descripcion": "Fútbol Tenis Recreativo: Partidos de fútbol tenis en parejas para mantener el contacto con el balón de manera lúdica.", "videoUrl": ""}
                ],
                "M": [
                    {"descripcion": "Juegos de Reacción y Coordinación Lúdica: Juegos grupales recreativos como 'el pillado con balón' o 'la cadena'.", "videoUrl": ""},
                    {"descripcion": "Rueda de Pases Suaves: Pases libres de primera en rondos de 5 jugadores con un defensor pasivo en el centro.", "videoUrl": ""}
                ],
                "V": [
                    {"descripcion": "Partido Recreativo Libre: Partido de fútbol 7 con posiciones libres para fomentar el disfrute del juego y distensión psicológica.", "videoUrl": ""},
                    {"descripcion": "Sesión de Estiramientos y Vuelta a la Calma: Estiramientos estáticos profundos asistidos e hidratación al finalizar el macrociclo.", "videoUrl": ""}
                ]
            }
            w_sesiones["L"][0]["actividades"] = recovery_activities["L"]
            w_sesiones["M"][0]["actividades"] = recovery_activities["M"]
            w_sesiones["V"][0]["actividades"] = recovery_activities["V"]
            
        week_obj = {
            "semana": week_num,
            "etapa": current_stage,
            "mesociclo": current_meso,
            "mes": current_month,
            "microcicloTipo": micro_type,
            "fechas": date_str,
            "sesiones": sessions_count,
            "tiempo": time_total,
            "tiempoMesociclo": "540" if current_meso == "Entratnte " else ("1080" if current_meso == "Basico  Desarrollador " else ("1080" if current_meso == "Basico  Estabilizador " else ("540" if current_meso == "Control " else ("1350" if current_meso == "Pre - Competitivo" else ("810" if current_meso == "Competitivo " else "540"))))),
            "dosificacion": week_dose,
            "mesocicloDetalle": {},
            "microcicloSesiones": w_sesiones
        }
        weeks.append(week_obj)
        
    return weeks

def generate_sub12_json():
    print("Parsing activities...")
    sessions_list = parse_sub12_activities()
    print("Building weeks...")
    weeks = build_sub12_weeks(sessions_list)
    
    # Save a temporary json for verification
    out_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\futbol_sub12.json"
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(weeks, f, indent=2, ensure_ascii=False)
    print(f"Generated Sub 12 JSON with {len(weeks)} weeks at {out_path}")

if __name__ == '__main__':
    generate_sub12_json()
