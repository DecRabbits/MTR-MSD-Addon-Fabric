import os

java = r'E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\common\src\main\java'
fixed = 0

for root, dirs, files in os.walk(java):
    for fn in files:
        if not fn.endswith('.java'):
            continue
        fp = os.path.join(root, fn)
        with open(fp, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()
        if 'FACING' not in content:
            continue
        imp = 'import static net.minecraft.world.level.block.state.properties.BlockStateProperties.FACING;'
        if imp in content:
            continue
        if 'import static net.minecraft.world.level.block.state.properties.BlockStateProperties' in content:
            continue
        lines = content.split('\n')
        idx = 1
        for i, line in enumerate(lines):
            if line.startswith('package '):
                idx = i + 1
                while idx < len(lines) and lines[idx].strip() == '':
                    idx += 1
                break
        lines.insert(idx, imp)
        content = '\n'.join(lines)
        with open(fp, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Fixed: {os.path.relpath(fp, java)}')
        fixed += 1

print(f'\nTotal: {fixed} files updated with FACING import')