import json
import os

def inject_sub8():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    sub8_path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\futbol_sub8.json"
    
    with open(sub8_path, 'r', encoding='utf-8') as f:
        sub8_weeks = json.load(f)
        
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    # Find futbol discipline
    futbol_discipline = None
    for d in data["disciplinas"]:
        if d["id"] == "futbol":
            futbol_discipline = d
            break
            
    if not futbol_discipline:
        print("Error: Futbol discipline not found in mockData.json!")
        return
        
    print("Found futbol discipline. Building and injecting Sub 8 category...")
    
    sub8_macro = {
        "id": "macro-futbol-sub8-1",
        "titulo": "Macrociclo de Fútbol en Iniciantes - Sub 8",
        "periodo": "PREPARATORIO",
        "descripcion": "Planificación de 26 semanas enfocada en el desarrollo de capacidades motrices, habilidades coordinativas, inicio técnico y socialización deportiva en la categoría Sub 8 del Club Beeper.",
        "objetivos": [
            "OBJETIVO: Desarrollar de manera integral las capacidades físicas coordinativas, la técnica individual de conducción, pase y remate, así como la ubicación básica en el campo de juego en los niños de la categoría Sub 8, promoviendo la motivación deportiva y el trabajo en equipo."
        ],
        "duracion": "26 semanas (Marzo - Agosto)",
        "metodologia": "Metodología global y explicativa con bases lúdico-formativas y pre-deportivas",
        "observaciones": "Monitoreo constante de motivación, confianza y control emocional a lo largo del proceso.",
        "semanas": sub8_weeks
    }
    
    sub8_category = {
        "id": "cat-futbol-sub8",
        "nombre": "Categoría Sub 8 (Formativo Inicial)",
        "macrociclos": [sub8_macro]
    }
    
    # Insert sub8 category. We want it to be ordered chronologically: Sub 6, Sub 8, Sub 10, Sub 12.
    categories = futbol_discipline.get("categorias", [])
    
    # Remove existing cat-futbol-sub8 if any (to avoid duplicates)
    categories = [c for c in categories if c["id"] != "cat-futbol-sub8"]
    
    # We find where to insert: right after sub6
    inserted = False
    for idx, c in enumerate(categories):
        if c["id"] == "cat-futbol-sub6":
            categories.insert(idx + 1, sub8_category)
            inserted = True
            break
            
    if not inserted:
        categories.append(sub8_category)
        
    futbol_discipline["categorias"] = categories
    
    # Save back
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print("Football Sub 8 successfully injected into mockData.json!")

if __name__ == '__main__':
    inject_sub8()
