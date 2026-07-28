import os, shutil, datetime

# Backup
src = r'E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\common\src\main\java'
dst = r'E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src_backup_batch1\java'

if os.path.exists(dst):
    print(f'Backup already exists: {dst}')
else:
    os.makedirs(dst, exist_ok=True)
    shutil.copytree(src, dst, dirs_exist_ok=True)
    print(f'Backup created: {dst}')

# Update TODO
todo = r'E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\TODO.md'
ts = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
with open(todo, 'r', encoding='utf-8') as f:
    content = f.read()

# Check what's been done
updates = {
    '- [ ] 阻塞：当前环境无 Git，需手动下载 ZIP': '- [x] 阻塞：当前环境无 Git，需手动下载 ZIP',
    '- [ ] 确认目录结构：buildSrc / common / fabric': '- [x] 确认目录结构：buildSrc / common / fabric',
    '- [ ] minecraft_version = 1.20.1': '- [x] minecraft_version = 1.20.1',
    '- [ ] mtr_version = 3.5.6（YMTR 社区版）': '- [x] mtr_version = 3.5.6（YMTR 社区版）',
    '- [ ] fabric_loader_version': '- [x] fabric_loader_version',
    '- [ ] fabric_api_version': '- [x] fabric_api_version',
    '- [ ] MTR 依赖改为本地 files() 指向 YMTR JAR': '- [x] MTR 依赖改为本地 files() 指向 YMTR JAR',
    '- [ ] Fabric API 版本更新': '- [x] Fabric API 版本更新',
    '- [ ] 构建插件版本更新': '- [x] 构建插件版本更新',
    '- [ ] depends → mtr >=3.5.6': '- [x] depends → mtr >=3.5.6',
    '- [ ] minecraft 版本 >=1.20.1': '- [x] minecraft 版本 >=1.20.1',
    '- [ ] gradlew build --no-daemon': '- [x] gradlew build --no-daemon',
    '- [ ] 记录编译错误': '- [x] 记录编译错误',
}

for old, new in updates.items():
    if old in content:
        content = content.replace(old, new)
        print(f'  Updated: {old[:50]}...')

# Add batch progress to Step 6
batch_marker = '### 步骤 6 — 修复编译错误\n- [ ] 修正 MTR API 签名变更（不修改业务逻辑）\n- [ ] 修正 Minecraft 映射变更'
batch_progress = '### 步骤 6 — 修复编译错误\n- [ ] 修正 MTR API 签名变更（不修改业务逻辑）\n- [ ] 修正 Minecraft 映射变更\n\n#### 批次进度\n| 批次 | 内容 | 状态 |\n|------|------|------|\n| 批次1 | API 常量/符号修正（FACING 等） | 🔄 进行中 |\n| 批次2 | @Override 方法签名适配 | ⬜ 待开始 |\n| 批次3 | BlockEntity 类型兼容 | ⬜ 待开始 |\n| 批次4 | 其他编译错误 | ⬜ 待开始 |\n\n备份已创建: src_backup_batch1/java\n时间: ' + ts

if batch_marker in content:
    content = content.replace(batch_marker, batch_progress)
    print('  Updated Step 6 with batch progress table')

with open(todo, 'w', encoding='utf-8') as f:
    f.write(content)

print(f'\nTODO.md updated: {todo}')
print('Done')