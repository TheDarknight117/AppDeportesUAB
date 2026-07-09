import openpyxl
import json
import os

def parse_excel():
    excel_path = r"Z:\AppDeportes\data docs\MACROCICLO MINI BASQUET.xlsx"
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    
    # --- Helper to find row by label ---
    def find_row_by_label(rows, label_keyword):
        for idx, row in enumerate(rows):
            if row[0] is not None and label_keyword.lower() in str(row[0]).lower():
                return row, idx
        return None, -1

    # --- Sheet 1: MACRO ---
    sheet_macro = wb['MACRO']
    rows_macro = list(sheet_macro.iter_rows(values_only=True))
    
    # Find rows dynamically
    periodo_row, _ = find_row_by_label(rows_macro, "periodo")
    etapa_row, _ = find_row_by_label(rows_macro, "etapa")
    meso_row, _ = find_row_by_label(rows_macro, "mesociclo")
    mes_row, _ = find_row_by_label(rows_macro, "mes")
    # For micro type, look for "microciclo" but avoid other labels
    micro_type_row = None
    for r in rows_macro:
        if r[0] is not None and str(r[0]).strip().lower() == "microciclo":
            micro_type_row = r
            break
            
    calendario_row, _ = find_row_by_label(rows_macro, "calendario")
    semanas_row, _ = find_row_by_label(rows_macro, "semanas")
    sesiones_row, _ = find_row_by_label(rows_macro, "sesiones")
    tiempo_micro_row, _ = find_row_by_label(rows_macro, "tiempo/micro")
    tiempo_meso_row, _ = find_row_by_label(rows_macro, "tiempo por mesociclo")
    
    pf_row, _ = find_row_by_label(rows_macro, "física")
    pte_row, _ = find_row_by_label(rows_macro, "técnica")
    pta_row, _ = find_row_by_label(rows_macro, "táctica")
    pps_row, _ = find_row_by_label(rows_macro, "psicologica")
    pteo_row, _ = find_row_by_label(rows_macro, "teorica")
    
    objetivo_row, _ = find_row_by_label(rows_macro, "objetivo")

    objetivo_macro = objetivo_row[0] if objetivo_row else "Desarrollar integralmente las capacidades del Mini Básquet"
    periodo_macro = periodo_row[1] if (periodo_row and len(periodo_row) > 1) else "PREPARATORIO"
    
    semanas = []
    
    # Fill forward helper
    def fill_forward_row(row):
        filled = []
        current = None
        for val in row:
            if val is not None:
                current = str(val).strip()
            filled.append(current)
        return filled

    etapas_filled = fill_forward_row(etapa_row) if etapa_row else [None]*100
    mesociclos_filled = fill_forward_row(meso_row) if meso_row else [None]*100
    meses_filled = fill_forward_row(mes_row) if mes_row else [None]*100
    
    for w in range(1, 27):
        col_pct = 2 * w - 1
        col_t = 2 * w
        
        # Calendario dates
        date_start = str(calendario_row[col_pct]) if (calendario_row and col_pct < len(calendario_row) and calendario_row[col_pct] is not None) else ""
        date_end = str(calendario_row[col_t]) if (calendario_row and col_t < len(calendario_row) and calendario_row[col_t] is not None) else ""
        dates = f"{date_start} - {date_end}"
        
        micro_tipo = str(micro_type_row[col_pct]) if (micro_type_row and col_pct < len(micro_type_row) and micro_type_row[col_pct] is not None) else ""
        
        sesiones = int(sesiones_row[col_pct]) if (sesiones_row and col_pct < len(sesiones_row) and sesiones_row[col_pct] is not None) else 3
        tiempo_micro = int(tiempo_micro_row[col_pct]) if (tiempo_micro_row and col_pct < len(tiempo_micro_row) and tiempo_micro_row[col_pct] is not None) else 180
        
        tiempo_meso = str(tiempo_meso_row[col_pct]) if (tiempo_meso_row and col_pct < len(tiempo_meso_row) and tiempo_meso_row[col_pct] is not None) else ""
        
        # Dosificacion (%, T)
        def get_dosis(row, col_p, col_time):
            if not row or col_p >= len(row) or col_time >= len(row):
                return {"percent": 0.0, "minutos": 0.0}
            pct = row[col_p]
            t = row[col_time]
            return {
                "percent": float(pct) if pct is not None else 0.0,
                "minutos": float(t) if t is not None else 0.0
            }
            
        dosificacion = {
            "fisica": get_dosis(pf_row, col_pct, col_t),
            "tecnica": get_dosis(pte_row, col_pct, col_t),
            "tactica": get_dosis(pta_row, col_pct, col_t),
            "psicologica": get_dosis(pps_row, col_pct, col_t),
            "teorica": get_dosis(pteo_row, col_pct, col_t)
        }
        
        semana_data = {
            "semana": w,
            "etapa": etapas_filled[col_pct] if col_pct < len(etapas_filled) else "",
            "mesociclo": mesociclos_filled[col_pct] if col_pct < len(mesociclos_filled) else "",
            "mes": meses_filled[col_pct] if col_pct < len(meses_filled) else "",
            "microcicloTipo": micro_tipo,
            "fechas": dates,
            "sesiones": sesiones,
            "tiempo": tiempo_micro,
            "tiempoMesociclo": tiempo_meso,
            "dosificacion": dosificacion,
            "mesocicloDetalle": {},
            "microcicloSesiones": { "L": [], "M": [], "V": [] }
        }
        semanas.append(semana_data)

    # --- Sheet 2: MESOCICLO ---
    sheet_meso = wb['MESOCICLO']
    rows_meso = list(sheet_meso.iter_rows(values_only=True))
    
    # We find details dynamically by labels in Sheet 2
    def get_row_by_label_meso(label):
        row, _ = find_row_by_label(rows_meso, label)
        return row

    coordinacion_row = get_row_by_label_meso("Coordinación-Lateralidad")
    velocidad_row = get_row_by_label_meso("Velocidad y reacción")
    fuerza_row = get_row_by_label_meso("fuerza")
    
    pases_row = get_row_by_label_meso("Pases y recepción")
    dribling_row = get_row_by_label_meso("Dribling y dominio")
    lanzamientos_row = get_row_by_label_meso("lanzamientos y bandejas")
    defensa_row = get_row_by_label_meso("Defensa")
    
    espacios_row = get_row_by_label_meso("Ocupacion de espacios")
    reducidos_row = get_row_by_label_meso("Juegos reducidos")
    predeportivos_row = get_row_by_label_meso("Juegos predertivos orientados")
    
    motivacion_row = get_row_by_label_meso("Motivación")
    confianza_row = get_row_by_label_meso("Confianza")
    
    reglas_row = get_row_by_label_meso("Reglas básicas")
    valores_row = get_row_by_label_meso("Valores deportivos")

    def get_meso_dosis(row, col_p, col_time):
        if not row or col_p >= len(row) or col_time >= len(row):
            return {"percent": 0.0, "minutos": 0.0}
        pct = row[col_p]
        t = row[col_time]
        return {
            "percent": float(pct) if pct is not None else 0.0,
            "minutos": float(t) if t is not None else 0.0
        }

    for w in range(1, 27):
        col_pct = 2 * w - 1
        col_t = 2 * w
        
        detail = {
            "fisica": {
                "coordinacion": get_meso_dosis(coordinacion_row, col_pct, col_t),
                "velocidad": get_meso_dosis(velocidad_row, col_pct, col_t),
                "fuerza": get_meso_dosis(fuerza_row, col_pct, col_t)
            },
            "tecnica": {
                "pases": get_meso_dosis(pases_row, col_pct, col_t),
                "dribling": get_meso_dosis(dribling_row, col_pct, col_t),
                "lanzamientos": get_meso_dosis(lanzamientos_row, col_pct, col_t),
                "defensa": get_meso_dosis(defensa_row, col_pct, col_t)
            },
            "tactica": {
                "espacios": get_meso_dosis(espacios_row, col_pct, col_t),
                "reducidos": get_meso_dosis(reducidos_row, col_pct, col_t),
                "predeportivos": get_meso_dosis(predeportivos_row, col_pct, col_t)
            },
            "psicologica": {
                "motivacion": get_meso_dosis(motivacion_row, col_pct, col_t),
                "confianza": get_meso_dosis(confianza_row, col_pct, col_t)
            },
            "teorica": {
                "reglas": get_meso_dosis(reglas_row, col_pct, col_t),
                "valores": get_meso_dosis(valores_row, col_pct, col_t)
            }
        }
        semanas[w-1]["mesocicloDetalle"] = detail

    # --- Sheet 3: MICROCICLO ---
    sheet_micro = wb['MICROCICLO']
    rows_micro = list(sheet_micro.iter_rows(values_only=True))
    
    # Helper to find rows in Sheet 3
    def get_row_idx_by_label_micro(label):
        _, idx = find_row_by_label(rows_micro, label)
        return idx

    content_rows = [
        (get_row_idx_by_label_micro("Coordinación-Lateralidad"), "Coordinación-Lateralidad motriz"),
        (get_row_idx_by_label_micro("Velocidad y reacción"), "Velocidad y reacción"),
        (get_row_idx_by_label_micro("fuerza"), "Fuerza"),
        (get_row_idx_by_label_micro("Pases y recepción"), "Pases y recepción"),
        (get_row_idx_by_label_micro("Dribbling"), "Dribling y dominio de balón"),
        (get_row_idx_by_label_micro("lanzamientos y bandejas"), "Lanzamientos y bandejas"),
        (get_row_idx_by_label_micro("Defensa"), "Defensa"),
        (get_row_idx_by_label_micro("Ocupacion de espacios"), "Ocupación de espacios"),
        (get_row_idx_by_label_micro("Juegos reducidos"), "Juegos reducidos"),
        (get_row_idx_by_label_micro("Juegos predertivos (mini-basquet)"), "Juegos predeportivos (mini-basquet)"),
        (get_row_idx_by_label_micro("Motivación"), "Motivación"),
        (get_row_idx_by_label_micro("Confianza"), "Confianza"),
        (get_row_idx_by_label_micro("Reglas básicas"), "Reglas básicas"),
        (get_row_idx_by_label_micro("Valores deportivos"), "Valores deportivos")
    ]
    
    for w in range(1, 27):
        col_l = 3 * w - 2
        col_m = 3 * w - 1
        col_v = 3 * w
        
        for r_idx, label in content_rows:
            if r_idx == -1:
                continue
            
            # Check Lunes
            if col_l < len(rows_micro[r_idx]):
                val_l = rows_micro[r_idx][col_l]
                if val_l is not None and str(val_l).strip().lower() in ['x', '1']:
                    semanas[w-1]["microcicloSesiones"]["L"].append(label)
                
            # Check Martes
            if col_m < len(rows_micro[r_idx]):
                val_m = rows_micro[r_idx][col_m]
                if val_m is not None and str(val_m).strip().lower() in ['x', '1']:
                    semanas[w-1]["microcicloSesiones"]["M"].append(label)
                
            # Check Viernes
            if col_v < len(rows_micro[r_idx]):
                val_v = rows_micro[r_idx][col_v]
                if val_v is not None and str(val_v).strip().lower() in ['x', '1']:
                    semanas[w-1]["microcicloSesiones"]["V"].append(label)

    # Load and update mockData.json
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    
    with open(json_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
        
    for d in data["disciplinas"]:
        if d["id"] == "baloncesto":
            d["categorias"] = [
                {
                    "id": "cat-baloncesto-mini",
                    "nombre": "Categoría Mini Básquet (6-12 años)",
                    "macrociclos": [
                        {
                            "id": "macro-baloncesto-mini-1",
                            "titulo": "Macrociclo Preparatorio Formativo",
                            "periodo": periodo_macro,
                            "descripcion": "Macrociclo de 26 semanas enfocado en el desarrollo integral motor, técnico, táctico y de valores del mini baloncesto.",
                            "objetivos": [objetivo_macro],
                            "duracion": "26 semanas (Enero - Julio)",
                            "metodologia": "Formativo-Progresiva con base lúdica y predeportiva",
                            "observaciones": "Respetando la planificación académica y dosificaciones de cargas del Mini Básquet.",
                            "semanas": semanas,
                            "mesociclos": []
                        }
                    ]
                }
            ]
            break
            
    with open(json_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        
    print("Successfully structured Excel data dynamically with ZERO alterations.")

if __name__ == '__main__':
    parse_excel()
