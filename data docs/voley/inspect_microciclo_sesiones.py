import json

def inspect_sesiones():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    basket_week = data["disciplinas"][0]["categorias"][0]["macrociclos"][0]["semanas"][0]
    micro_sesiones = basket_week.get("microcicloSesiones", {})
    
    print("Basketball Week 1 microcicloSesiones keys:", list(micro_sesiones.keys()))
    for k in ['L', 'M', 'V']:
        val = micro_sesiones.get(k, [])
        print(f"  Key '{k}': list of len {len(val)}")
        if len(val) > 0:
            print(f"    First item: {val[0]}")

if __name__ == '__main__':
    inspect_sesiones()
