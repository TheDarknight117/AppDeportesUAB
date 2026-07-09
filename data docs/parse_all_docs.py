import docx
import os

doc_mapping = {
    "Coordinación-Lateralidad motriz": "COORDINACION-LATERALIDAD MOTRIZ.docx",
    "Velocidad y reacción": "VELOCIDAD Y REACCION.docx",
    "Fuerza": "FUERZA.docx",
    "Pases y recepción": "PASES Y RECEPCION.docx",
    "Dribling y dominio de balón": "DRIBBLING.docx",
    "Lanzamientos y bandejas": "LANZAMIENTOS Y BANDEJAS.docx",
    "Defensa": "DEFENSA.docx",
    "Ocupación de espacios": "OCUPACIÓN DE ESPACIOS.docx",
    "Juegos reducidos": "JUEGOS REDUCIDOS.docx",
    "Juegos predeportivos (mini-basquet)": "JUEGOS PRE-DEPORTIVOS.docx"
}

def check_all_docs():
    folder = r"Z:\AppDeportes\data docs"
    for label, filename in doc_mapping.items():
        filepath = os.path.join(folder, filename)
        if not os.path.exists(filepath):
            print(f"MISSING: {filename}")
            continue
            
        try:
            doc = docx.Document(filepath)
            print(f"OK: {filename} -> {len(doc.tables)} tables")
        except Exception as e:
            print(f"ERROR reading {filename}: {e}")

if __name__ == '__main__':
    check_all_docs()
