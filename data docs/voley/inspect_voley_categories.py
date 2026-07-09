import json

def inspect_voley():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    voley = None
    for d in data["disciplinas"]:
        if d["id"] == "voleibol":
            voley = d
            break
            
    if not voley:
        print("Voleibol not found!")
        return
        
    print("Voleibol details:")
    for c in voley.get("categorias", []):
        print(f"Category: {c['id']} - {c['nombre']}")
        for m in c.get("macrociclos", []):
            print(f"  Macrocycle: {m['id']} - {m['titulo']}")

if __name__ == '__main__':
    inspect_voley()
