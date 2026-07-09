import os
import docx
from urllib.parse import urlparse

doc_mapping = {
    "COORDINACION-LATERALIDAD MOTRIZ.docx": "coordinacion",
    "DEFENSA.docx": "defensa",
    "DRIBBLING.docx": "dribbling",
    "FUERZA.docx": "fuerza",
    "JUEGOS PRE-DEPORTIVOS.docx": "pre-deportivos",
    "JUEGOS REDUCIDOS.docx": "reducidos",
    "LANZAMIENTOS Y BANDEJAS.docx": "lanzamientos",
    "OCUPACIÓN DE ESPACIOS.docx": "espacios",
    "PASES Y RECEPCION.docx": "pases",
    "VELOCIDAD Y REACCION.docx": "velocidad"
}

def extract_domains():
    folder = r"Z:\AppDeportes\data docs"
    unique_domains = set()
    links = []
    
    # We list files in folder to find them dynamically
    files = os.listdir(folder)
    
    for filename in files:
        if not filename.endswith('.docx'):
            continue
        filepath = os.path.join(folder, filename)
        try:
            doc = docx.Document(filepath)
            for t_idx, table in enumerate(doc.tables):
                for row in table.rows[1:]:
                    if len(row.cells) >= 2:
                        url = row.cells[1].text.strip()
                        if url:
                            links.append((filename, t_idx, url))
                            parsed_url = urlparse(url)
                            if parsed_url.netloc:
                                unique_domains.add(parsed_url.netloc)
        except Exception as e:
            print(f"Error reading {filename}: {e}")
            
    print("--- UNIQUE DOMAINS FOUND ---")
    for domain in sorted(list(unique_domains)):
        print(domain)
        
    print("\n--- SAMPLE LINKS BY DOMAIN ---")
    domain_samples = {}
    for filename, t_idx, url in links:
        parsed_url = urlparse(url)
        domain = parsed_url.netloc
        if domain not in domain_samples:
            domain_samples[domain] = []
        if len(domain_samples[domain]) < 5:
            domain_samples[domain].append((filename, t_idx, url))
            
    for domain, samples in domain_samples.items():
        print(f"\nDomain: {domain}")
        for fn, t_idx, url in samples:
            print(f"  File: {fn} (Table {t_idx}) -> {url}")

if __name__ == '__main__':
    extract_domains()
