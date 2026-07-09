import json

def inspect_fields():
    json_path = r"Z:\AppDeportes\src\infrastructure\storage\mockData.json"
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    basket_week = data["disciplinas"][0]["categorias"][0]["macrociclos"][0]["semanas"][0]
    print("Basketball Week 1 fields:")
    for k in basket_week.keys():
        val = basket_week[k]
        val_type = type(val).__name__
        if val_type in ['dict', 'list']:
            print(f"  {k}: {val_type} (keys/len: {list(val.keys()) if val_type == 'dict' else len(val)})")
        else:
            print(f"  {k}: {val_type} = {val}")

if __name__ == '__main__':
    inspect_fields()
