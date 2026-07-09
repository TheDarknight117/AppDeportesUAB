import re

def list_micros():
    path = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_minis_activities.txt"
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    micros = re.findall(r'>>>.*?<<<', content)
    print("=== EXTRACTED MICROCYCLES IN TXT ===")
    for m in micros:
        print(m)

if __name__ == '__main__':
    list_micros()
