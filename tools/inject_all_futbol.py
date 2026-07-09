import json
import os

def inject_futbol():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    
    # 1. Load the generated JSON files
    sub6_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\futbol_sub6.json"
    sub10_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\futbol_sub10.json"
    sub12_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\futbol_sub12.json"
    
    with open(sub6_path, 'r', encoding='utf-8') as f:
        sub6_weeks = json.load(f)
        
    with open(sub10_path, 'r', encoding='utf-8') as f:
        sub10_weeks = json.load(f)
        
    with open(sub12_path, 'r', encoding='utf-8') as f:
        sub12_weeks = json.load(f)
        
    # 2. Read the main mockData.json
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    # 3. Find futbol discipline
    futbol_discipline = None
    for d in data["disciplinas"]:
        if d["id"] == "futbol":
            futbol_discipline = d
            break
            
    if not futbol_discipline:
        print("Error: Futbol discipline not found in mockData.json!")
        return
        
    print("Found futbol discipline. Overwriting categories...")
    
    # 4. Construct the macrocycles objects
    sub6_macro = {
        "id": "macro-futbol-sub6-1",
        "titulo": "Macrociclo Preparatorio Formativo - Sub 6",
        "periodo": "PREPARATORIO",
        "descripcion": "Planificación de 25 semanas enfocada en el desarrollo de capacidades motrices, locomotrices y familiarización con el balón en la categoría Sub 6.",
        "objetivos": [
            "OBJETIVO: Desarrollar las capacidades motrices básicas (coordinación, equilibrio, lateralidad y esquema corporal) mediante un enfoque lúdico y pre-deportivo, logrando sentar las bases biomecánicas del fútbol en niños de 6 años."
        ],
        "duracion": "25 semanas (Marzo - Agosto)",
        "metodologia": "Lúdico-recreativa y motriz general",
        "observaciones": "Enfocado al desarrollo físico y estimulación psicomotriz.",
        "semanas": sub6_weeks
    }
    
    sub10_macro = {
        "id": "macro-futbol-sub10-1",
        "titulo": "Macrociclo Preparatorio Formativo - Sub 10",
        "periodo": "PREPARATORIO",
        "descripcion": "Planificación de 26 semanas enfocada en la iniciación técnica y física general en la categoría Sub 10.",
        "objetivos": [
            "OBJETIVO: Desarrollar las habilidades físicas, técnicas y tácticas básicas en niños de 10 años que se encuentran en etapa de iniciación deportiva, estableciendo las bases para la práctica colectiva del fútbol."
        ],
        "duracion": "26 semanas (Marzo - Agosto)",
        "metodologia": "Formativo-progresiva, analítica y global combinada",
        "observaciones": "Prioridad en el pase, recepción, regate y conocimiento de reglas básicas.",
        "semanas": sub10_weeks
    }
    
    sub12_macro = {
        "id": "macro-futbol-sub12-1",
        "titulo": "Macrociclo Formativo de Fútbol Base - Sub 12",
        "periodo": "PREPARATORIO Y COMPETITIVO",
        "descripcion": "Planificación de 22 semanas enfocada en el perfeccionamiento de capacidades físicas, técnicas, tácticas, teóricas y psicológicas en la categoría Sub 12.",
        "objetivos": [
            "OBJETIVO: Desarrollar integralmente las capacidades técnicas, tácticas y físicas de los futbolistas de la categoría Sub 12, fortaleciendo el juego colectivo, la toma de decisiones y la comprensión del juego formativo."
        ],
        "duracion": "22 semanas (Enero - Junio)",
        "metodologia": "Analítico-global integrando técnica con toma de decisiones",
        "observaciones": "Claras transiciones físicas y tácticas con soporte de videos demostrativos.",
        "semanas": sub12_weeks
    }
    
    # 5. Overwrite categories
    futbol_discipline["categorias"] = [
        {
            "id": "cat-futbol-sub6",
            "nombre": "Categoría Sub 6 (Iniciación)",
            "macrociclos": [sub6_macro]
        },
        {
            "id": "cat-futbol-sub10",
            "nombre": "Categoría Sub 10 (Formativo)",
            "macrociclos": [sub10_macro]
        },
        {
            "id": "cat-futbol-sub12",
            "nombre": "Categoría Sub 12 (Avanzado)",
            "macrociclos": [sub12_macro]
        }
    ]
    
    # 6. Save back to mockData.json
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print(f"Football Sub 6, Sub 10, and Sub 12 data successfully injected into {json_path}!")

if __name__ == '__main__':
    inject_futbol()
