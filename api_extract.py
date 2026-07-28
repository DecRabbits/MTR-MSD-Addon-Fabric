import zipfile, os

ymtr_path = r'E:\\AstrBot_Docs\\TUMC\\MTR\\MTR-fabric-1.20.1-3.5.6.jar'
output_dir = r'E:\\AstrBot_Docs\\TUMC\\YMTR_MSD_Port\\api_analysis'
os.makedirs(output_dir, exist_ok=True)

with zipfile.ZipFile(ymtr_path, 'r') as z:
    for entry in z.namelist():
        if entry.startswith('mtr/block/IBlock') or entry.startswith('mtr/mappings/BlockDirectionalMapper'):
            z.extract(entry, output_dir)
            print(f'Extracted: {entry}')