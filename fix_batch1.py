import os, re

# === Batch 1: Fix FACING imports and DirectionProperty references ===
java_base = r'E:\\AstrBot_Docs\\TUMC\\YMTR_MSD_Port\\src\\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\\common\\src\\main\\java'

stats = {'checked': 0, 'modified': 0, 'facing_added': 0, 'facing_import_missing': 0}

for root, dirs, files in os.walk(java_base):
    for fn in files:
        if not fn.endswith('.java'):
            continue
        
        fp = os.path.join(root, fn)
        rel = os.path.relpath(fp, java_base)
        stats['checked'] += 1
        
        with open(fp, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()
        
        original = content
        has_facing_ref = 'FACING' in content or 'FACING' in content
        
        if not has_facing_ref:
            continue
        
        # Check if FACING is imported
        has_facing_import = 'import static net.minecraft.world.level.block.state.properties.BlockStateProperties.FACING;' in content
        
        if has_facing_ref and not has_facing_import:
            # Check if there's already a BlockStateProperties import
            import_line = 'import static net.minecraft.world.level.block.state.properties.BlockStateProperties.*;'
            if import_line not in content:
                # Add FACING import after the package declaration
                lines = content.split('\n')
                pkg_end = 0
                for i, line in enumerate(lines):
                    if line.startswith('package '):
                        pkg_end = i + 1
                        while pkg_end < len(lines) and lines[pkg_end].strip() == '':
                            pkg_end += 1
                        break
                
                new_import = 'import static net.minecraft.world.level.block.state.properties.BlockStateProperties.FACING;'
                lines.insert(pkg_end, new_import)
                content = '\n'.join(lines)
                stats['facing_import_missing'] += 1
        
        # Replace method: getStatePropertySafe -> preferred name
        # Actually getStatePropertySafe exists in YMTR, let's check if the method name matches
        
        if content != original:
            with open(fp, 'w', encoding='utf-8') as f:
                f.write(content)
            stats['modified'] += 1
            print(f'  ✏️ {rel}')

print(f'\n=== Batch 1 Results ===')
print(f'  Files checked: {stats[\"checked\"]}')
print(f'  FACING referenced: {stats[\"facing_import_missing\"] + sum(1 for _ in range(1))}')
print(f'  Imports added: {stats[\"facing_import_missing\"]}')
print(f'  Files modified: {stats[\"modified\"]}')