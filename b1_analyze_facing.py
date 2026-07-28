import subprocess, os, zipfile, re

# 1. Find ALL FACING references in MSD source code
msd_src = r'E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\common\src\main\java'
facing_refs = []

for root, dirs, files in os.walk(msd_src):
    for f in files:
        if f.endswith('.java'):
            fp = os.path.join(root, f)
            with open(fp, 'r', encoding='utf-8', errors='replace') as fh:
                lines = fh.readlines()
            for i, line in enumerate(lines, 1):
                if 'FACING' in line:
                    facing_refs.append((fp, i, line.rstrip()))

print(f'=== FACING references in MSD: {len(facing_refs)} ===')
for fp, lineno, line in facing_refs[:30]:
    print(f'{os.path.relpath(fp, msd_src)}:{lineno}: {line.strip()}')

# 2. Check MTR 3.2.2 backup JAR for FACING
backup = r'E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\backup\checkouts\mtr-common.jar'
if os.path.exists(backup):
    tmp = r'E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\_mtr322_tmp'
    os.makedirs(tmp, exist_ok=True)
    with zipfile.ZipFile(backup, 'r') as z:
        for name in z.namelist():
            if name.endswith('.class') and ('mtr/block/IBlock' in name or 'mtr/mappings/BlockDirectional' in name):
                z.extract(name, tmp)
    javap = r'C:\Users\Administrator\AppData\Local\Programs\Eclipse Adoptium\jdk-17.0.14.7-hotspot\bin\javap.exe'
    
    # Check IBlock first
    r = subprocess.run([javap, '-public', '-classpath', tmp, 'mtr.block.IBlock'], capture_output=True, text=True)
    print(f'\n=== MTR 3.2.2 IBlock (searching for FACING) ===')
    for line in r.stdout.split('\n'):
        if 'FACING' in line or 'FACING' in line or 'getStatePropertySafe' in line or 'getVoxelShape' in line:
            print(f'  {line.strip()}')
    
    # Check BlockDirectionalMapper
    r = subprocess.run([javap, '-public', '-classpath', tmp, 'mtr.mappings.BlockDirectionalMapper'], capture_output=True, text=True)
    print(f'\n=== MTR 3.2.2 BlockDirectionalMapper ===')
    for line in r.stdout.split('\n'):
        if 'FACING' in line or 'FACING' in line:
            print(f'  {line.strip()}')

# 3. Check YMTR 3.5.6 for FACING equivalent
ymtr_api = r'E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\api_analysis'
javap = r'C:\Users\Administrator\AppData\Local\Programs\Eclipse Adoptium\jdk-17.0.14.7-hotspot\bin\javap.exe'

for cls_name in ['mtr.mappings.BlockDirectionalMapper']:
    r = subprocess.run([javap, '-public', '-classpath', ymtr_api, cls_name], capture_output=True, text=True)
    print(f'\n=== YMTR 3.5.6 {cls_name} ===')
    for line in r.stdout.split('\n'):
        if any(kw in line for kw in ['FACING', 'FACING', 'DIRECTION', 'DirectionProperty', 'class_2754']):
            print(f'  {line.strip()}')
    print('  (full output for reference:)')
    for line in r.stdout.split('\n'):
        if 'class_2754' in line:
            print(f'  {line.strip()}')