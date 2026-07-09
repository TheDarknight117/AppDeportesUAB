import json

def inspect_json():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    print("=== DISCIPLINES IN JSON ===")
    for d in data["disciplinas"]:
        print(f"Discipline: {d['id']} - {d['nombre']}")
        for c in d.get("categorias", []):
            print(f"  Category: {c['id']} - {c['nombre']}")
            for m in c.get("macrociclos", []):
                print(f"    Macrocycle: {m['id']} - {m['titulo']}")
                if "semanas" in m:
                    print(f"      Weeks count: {len(m['semanas'])}")

if __name__ == '__main__':
    inspect_json()
