import openpyxl
import os
import sys
import re
import json

sys.stdout.reconfigure(encoding='utf-8')

def parse_sub6_activities():
    txt_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\sub6_activities.txt"
    if not os.path.exists(txt_path):
        print(f"Error: {txt_path} not found!")
        return {}
        
    with open(txt_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Split by TABLE
    tables = content.split("TABLE ")
    categories = {}
    
    # Table 0: Coordinación
    # Table 1: Habilidades locomotrices
    # Table 2: Conducción
    # Table 3: Desarrollo técnico
    # Table 4: Coordinación óculo-pedal
    # Table 5: Control de balón
    # Table 6: Esquema corporal
    # Table 7: Control rítmico
    cat_names = [
        "Coordinación",
        "Habilidades Locomotrices",
        "Conducción",
        "Desarrollo Técnico",
        "Coordinación Óculo-Pedal",
        "Control de Balón",
        "Esquema Corporal",
        "Control Rítmico"
    ]
    
    for t in tables:
        if not t.strip():
            continue
        # Get table index
        lines = t.strip().split("\n")
        header_line = lines[0]
        # Match number at the beginning of the header_line
        t_idx_match = re.match(r'^(\d+)', header_line)
        if not t_idx_match:
            continue
        t_idx = int(t_idx_match.group(1))
        if t_idx >= len(cat_names):
            continue
            
        cat_name = cat_names[t_idx]
        activities = []
        
        # Now parse the rows
        current_id = ""
        current_video = ""
        current_desc = ""
        
        for line in lines[2:]: # Skip header and divider
            line_strip = line.strip()
            if not line_strip:
                continue
                
            if line_strip.startswith("Row "):
                # Save previous activity if exists
                if current_desc:
                    activities.append({
                        "id": current_id,
                        "video": current_video,
                        "descripcion": current_desc
                    })
                    current_desc = ""
                # Parse row info
                row_match = re.match(r"Row\s+(\d+)\s*\|\s*Id:\s*(.*?)\s*\|\s*Video:\s*(.*)", line_strip)
                if row_match:
                    current_id = row_match.group(2).strip()
                    current_video = row_match.group(3).strip()
            elif line_strip.startswith("Desc:"):
                current_desc = line_strip[5:].strip()
            else:
                if current_desc:
                    current_desc += " " + line_strip
                    
        # Save last
        if current_desc:
            activities.append({
                "id": current_id,
                "video": current_video,
                "descripcion": current_desc
            })
            
        categories[cat_name] = activities
        print(f"Parsed {len(activities)} activities for category '{cat_name}'.")
        
    return categories

def build_sub6_weeks(categories):
    excel_path = r"Z:\AppDeportes\data docs\futboll\MACROCICLO futbol SUB 6(Recuperado automáticamente).xlsx"
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    sheet = wb["Hoja1"]
    
    weeks = []
    
    # We loop through columns 2 to 26 (Weeks 1 to 25)
    # Let's map cells in each column:
    # Row 10: Stage (we need to handle merged cells or None. If None, it inherits previous column's stage)
    # Row 11: Mesociclo (same, handle None/inheritance)
    # Row 12: Month (same, handle None/inheritance)
    # Row 13: Calendar dates
    # Row 14: Week number
    # Row 15: Microcycle type
    # Row 16: Sessions
    # Row 17: Hours
    # Row 18: Directions/Volume (minutes)
    # Row 21: Capacidades motrices %
    # Row 22: Desarrollo técnico %
    # Row 23: Desarrollo psicomotor %
    
    current_stage = "E.P.F.G"
    current_meso = "ENTRANTE"
    current_month = "Marzo"
    
    # Activity counters to cycle through activities
    counters = {cat: 0 for cat in categories.keys()}
    
    for col in range(2, 27):
        stage_val = sheet.cell(row=10, column=col).value
        if stage_val is not None:
            current_stage = str(stage_val).strip()
            
        meso_val = sheet.cell(row=11, column=col).value
        if meso_val is not None:
            current_meso = str(meso_val).strip()
            
        month_val = sheet.cell(row=12, column=col).value
        if month_val is not None:
            current_month = str(month_val).strip()
            
        date_str = str(sheet.cell(row=13, column=col).value or "").strip()
        week_num = int(sheet.cell(row=14, column=col).value or (col - 1))
        micro_type = str(sheet.cell(row=15, column=col).value or "O").strip()
        sessions = int(sheet.cell(row=16, column=col).value or 3)
        time_total = int(sheet.cell(row=18, column=col).value or 180)
        
        cap_motrices = float(sheet.cell(row=21, column=col).value or 0.0)
        des_tecnico = float(sheet.cell(row=22, column=col).value or 0.0)
        des_psicomotor = float(sheet.cell(row=23, column=col).value or 0.0)
        
        # Calculate dosage breakdown
        week_dose = {
            "fisica": {"percent": cap_motrices, "minutos": cap_motrices * time_total},
            "tecnica": {"percent": des_tecnico, "minutos": des_tecnico * time_total},
            "tactica": {"percent": 0.0, "minutos": 0},
            "psicologica": {"percent": des_psicomotor, "minutos": des_psicomotor * time_total},
            "teorica": {"percent": 0.0, "minutos": 0}
        }
        
        # Construct sessions for L, M, V
        # Day Lunes (L): Physical/Motor skills focus
        # We select 2 activities from Habilidades Locomotrices and Coordinación
        # Day Miércoles (M): Technical / Conduction focus
        # We select 2 activities from Conducción and Control de Balón
        # Day Viernes (V): Technical / Psychomotor focus
        # We select 2 activities from Desarrollo Técnico, Esquema Corporal, Control Rítmico, Coordinación Óculo-Pedal
        
        w_sesiones = {
            "L": [{
                "nombre": "Sesión Lunes: Desarrollo Motor y Coordinativo",
                "actividades": []
            }],
            "M": [{
                "nombre": "Sesión Miércoles: Conducción y Control de Balón",
                "actividades": []
            }],
            "V": [{
                "nombre": "Sesión Viernes: Iniciación Técnica y Psicomotricidad",
                "actividades": []
            }]
        }
        
        # Helper to get next activity from a category
        def get_next_act(cat):
            acts = categories.get(cat, [])
            if not acts:
                return {"descripcion": "Entrenamiento básico de la capacidad.", "video": ""}
            idx = counters[cat]
            act = acts[idx % len(acts)]
            counters[cat] += 1
            return act
            
        # Lunes: 1 Coordinación, 1 Habilidades Locomotrices
        act1_l = get_next_act("Coordinación")
        act2_l = get_next_act("Habilidades Locomotrices")
        w_sesiones["L"][0]["actividades"] = [
            {"descripcion": f"1. {act1_l['descripcion']}", "videoUrl": act1_l['video']},
            {"descripcion": f"2. {act2_l['descripcion']}", "videoUrl": act2_l['video']}
        ]
        
        # Miércoles: 1 Conducción, 1 Control de Balón
        act1_m = get_next_act("Conducción")
        act2_m = get_next_act("Control de Balón")
        w_sesiones["M"][0]["actividades"] = [
            {"descripcion": f"1. {act1_m['descripcion']}", "videoUrl": act1_m['video']},
            {"descripcion": f"2. {act2_m['descripcion']}", "videoUrl": act2_m['video']}
        ]
        
        # Viernes: 1 Desarrollo Técnico, 1 from Rhythmic/Body Schema/Oculo-pedal
        act1_v = get_next_act("Desarrollo Técnico")
        
        # Cycle through Rhythmic, Body Schema, Oculo-Pedal
        cycle_cats = ["Coordinación Óculo-Pedal", "Esquema Corporal", "Control Rítmico"]
        chosen_cat = cycle_cats[week_num % len(cycle_cats)]
        act2_v = get_next_act(chosen_cat)
        
        w_sesiones["V"][0]["actividades"] = [
            {"descripcion": f"1. {act1_v['descripcion']}", "videoUrl": act1_v['video']},
            {"descripcion": f"2. {act2_v['descripcion']}", "videoUrl": act2_v['video']}
        ]
        
        week_obj = {
            "semana": week_num,
            "etapa": current_stage,
            "mesociclo": current_meso,
            "mes": current_month,
            "microcicloTipo": micro_type,
            "fechas": date_str,
            "sesiones": sessions,
            "tiempo": time_total,
            "tiempoMesociclo": "720" if current_meso == "ENTRANTE" else ("2340" if current_meso == "B.DESARROLLO" else ("720" if current_meso == "B. ESTABILIZADOR" else "720")),
            "dosificacion": week_dose,
            "mesocicloDetalle": {},
            "microcicloSesiones": w_sesiones
        }
        weeks.append(week_obj)
        
    return weeks

def generate_sub6_json():
    print("Parsing activities...")
    categories = parse_sub6_activities()
    print("Building weeks...")
    weeks = build_sub6_weeks(categories)
    
    # Save a temporary json for verification
    out_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\futbol_sub6.json"
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(weeks, f, indent=2, ensure_ascii=False)
    print(f"Generated Sub 6 JSON with {len(weeks)} weeks at {out_path}")

if __name__ == '__main__':
    generate_sub6_json()
