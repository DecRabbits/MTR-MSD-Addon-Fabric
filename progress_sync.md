# YMTR_MSD_Port — 进度同步 (重启前快照)

| 步骤 | 状态 |
|------|------|
| **步骤 1 — 获取源码** | ✅ 完成 |
| **步骤 2 — 更新 gradle.properties** | ✅ 完成 — `mtr_version=3.5.6` |
| **步骤 3 — 更新 build.gradle** | ✅ 完成 |
| **步骤 4 — 更新 fabric.mod.json** | ✅ 完成 |
| **步骤 5 — 首次构建** | ⏳ 阻塞 — 代理限速/锁文件残留 |
| **步骤 6 — 修复编译错误** | ⬜ 待执行 |
| **步骤 7 — 运行时测试** | ⬜ 待执行 |

## 已完成的修改

### gradle.properties
- `mtr_version=3.2.2` → `3.5.6`
- 启用系统代理转发 (`127.0.0.1:10081`)

### root build.gradle
- `setupLibrary` 改为复制本地 YMTR JAR (`../../../MTR/MTR-fabric-1.20.1-3.5.6.jar`)
- 移除 Forge 相关下载与复制操作

### fabric.mod.json
- `minecraft` → `>=1.20.1`
- `mtr` → `>=3.5.6`

### gradle-wrapper.properties
- 已修改指向桌面本地文件（重启后需确认路径正确）

## 已知问题
1. Gradle Wrapper 在代理环境下下载速度过慢（132 MB 大文件）
2. 多次中断导致 Loom 缓存锁残留
3. Gradle 8.6 发行版已在桌面就绪 (132,788,867 bytes)

## 重启后前置条件
- `gradle-8.6-bin.zip` 存在于桌面
- 所有 Java 进程已终止
- 网络代理就绪