import os

path = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\build.gradle"
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split('\n')
for i, line in enumerate(lines, 1):
    if 'flatDir' in line or 'local_deps' in line or 'terraformersmc' in line:
        print(f"{i}: {line}")