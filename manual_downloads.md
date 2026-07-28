# 手动下载清单

## 已就绪 ✅
| 文件 | 状态 |
|------|------|
| Gradle 8.6-bin.zip | 已下载至桌面 (132 MB) |
| YMTR-fabric-1.20.1-3.5.6.jar | 已就位 |
| Fabric API 0.92.11+1.20.1.jar | 已下载 |
| MSD 源码 | 已解压 |

## 需手动下载（构建时自动拉取，若代理断连则需提前下载）

以下为 Gradle 构建过程中自动下载的文件，若代理不稳定，可预下载至对应缓存目录：

### 1. Minecraft 映射文件
```
https://storage.zbx1425.cn/mtr-artifacts/Minecraft-Mappings/1.20.zip
```
放置至: `%USERPROFILE%\.gradle\caches\fabric-loom\minecraft-mappings\1.20.zip`

### 2. YMTR 运行时 JAR（如本地 files() 引用已配好则无需）
已使用本地文件引用方式，无需额外下载。

## 重启后操作流程
1. 重启电脑
2. 确认桌面 `gradle-8.6-bin.zip` 存在 (132 MB)
3. 通知我继续执行构建