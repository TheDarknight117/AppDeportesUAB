import os
import zipfile
import shutil

def extract_docx_images():
    docx_path = r"Z:\AppDeportes\data docs\voley\MACROCICLO VOLEIBOL BABYS.docx"
    output_dir = r"C:\Users\jhona\.gemini\antigravity\brain\596e649f-8e1c-413d-87f4-a23d751a8058\scratch\voley_babys_media"
    
    os.makedirs(output_dir, exist_ok=True)
    
    if not os.path.exists(docx_path):
        print(f"Error: {docx_path} does not exist.")
        return
        
    with zipfile.ZipFile(docx_path, 'r') as archive:
        image_count = 0
        for file in archive.namelist():
            if file.startswith('word/media/'):
                filename = os.path.basename(file)
                dest_path = os.path.join(output_dir, filename)
                with archive.open(file) as source, open(dest_path, 'wb') as target:
                    shutil.copyfileobj(source, target)
                image_count += 1
                print(f"Extracted {filename} to {dest_path} ({os.path.getsize(dest_path)} bytes)")
                
    print(f"\nTotal images extracted: {image_count}")

if __name__ == '__main__':
    extract_docx_images()
