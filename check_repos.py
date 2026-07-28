import os

path = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\build.gradle"
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split('\n')
print("=== Repositories block ===")
in_repos = False
for i, line in enumerate(lines, 1):
    if 'repositories {' in line:
        in_repos = True
    if in_repos:
        print(f"{i}: {line}")
        if line.strip() == '}' and i > 140:  # end of allprojects block
            # Check if this is the allprojects' closing brace
            pass
        if 'afterEvaluate' in line:
            break