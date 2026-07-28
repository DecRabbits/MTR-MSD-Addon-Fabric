# MTR Station Decoration Addon (MSD)

## 模组发布说明

### 版本信息

| 项目 | 值 |
|------|-----|
| **模组名称** | MTR Station Decoration Addon（车站装饰扩展） |
| **模组ID** | `msd` |
| **当前版本** | `1.20.1-1.3.4-compat` |
| **目标Minecraft版本** | 1.20.1 |
| **模组加载器** | Fabric |
| **许可证** | MIT |
| **作者** | AIDA64S#4031, Santorsia#3166, Nemo#3465 |

---

### 前置依赖

| 前置模组 | 版本要求 | 说明 |
|---------|---------|------|
| **Yomi's Minecraft Transit Railway (YMTR)** | `>=1.20.1-3.5.6` | **必要** — 本模组的基础依赖，提供铁路系统核心API。非官方MTR社区分支，修复了1.20.1-3.2.2版本的多个遗留问题并增加了新功能。 |
| **Fabric API** | `>=0.92.11+1.20.1` | **必要** — Fabric模组开发基础库。 |
| **Fabric Loader** | `>=0.19.3` | **必要** — Fabric模组加载器。 |
| **Mod Menu** | `>=7.2.2` | **可选** — 提供配置界面入口。 |

> ⚠️ **注意**：本模组**不兼容**官方 MTR（Minecraft Transit Railway），必须使用 YMTR（Yomi's Minecraft Transit Railway）作为前置。YMTR 可在 Modrinth 或 MTRBBS 论坛获取。

> ⚠️ **注意**：本模组**仅支持 Fabric**，不支持 Forge 或 NeoForge。

---

### 模组说明

MTR Station Decoration Addon 是为 Minecraft Transit Railway 模组设计的车站装饰扩展包，在原版 MTR 的基础上增加了大量车站装饰方块和接触网系统。

#### 主要内容

**车站装饰方块**
- 山手线风格 PIDS（4面/5面/6面/7面旅客信息显示屏）
- 山手线铁路标志（2段至7段，奇偶方向）
- 车站名称标志（多种样式）
- 横/竖式显示板
- Yuuni 风格 PIDS、标志牌、售票机
- 大厅座椅（侧边/中间/镜像）
- 监控摄像头（天花板/墙面）
- 天花板（含灯版本）
- 装饰楼梯、地板、书本、笔记本电脑
- 扶手楼梯（含镜像版本）
- 垃圾桶

**接触网系统**
- 柔性接触网节点及支架
- 刚性接触网节点
- 短臂接触网节点
- 过渡接触网节点
- 腕臂支撑架（柱顶/侧边/中间等多种配置）
- 电力杆及电力节点
- 接触网连接器/拆除器工具

---

### 安装方法

1. 确保已安装 **Fabric Loader 0.19.3+**
2. 将以下模组 JAR 文件放入 `.minecraft/mods/` 目录：
   - `fabric-api-0.92.11+1.20.1.jar`
   - `YMTR-fabric-1.20.1-3.5.6.jar`
   - `MTR-MSD-Addon-fabric-1.20.1-3.5.6-1.3.4-compat.jar`
   - （可选）`modmenu-7.2.2.jar`
3. 启动游戏

---

### 构建指南（开发者）

如需从源码自行构建：

**前置条件：**
- JDK 17
- Git

**步骤：**
```bash
git clone <仓库地址>
cd MTR-Station-Decoration-Addon-mtr-3.2.2-1.20
# 确保 YMTR JAR 位于 ../MTR/MTR-fabric-1.20.1-3.5.6.jar
./gradlew setupLibrary
./gradlew :fabric:build --no-daemon
```

构建产物位于：`fabric/build/libs/MTR-MSD-Addon-fabric-*.jar`

---

### 许可证与版权声明

本项目基于 **MIT License** 发布，包含以下贡献者的版权：

```
MIT License

Copyright (c) 2023 AIDA64S — MTR Station Decoration Addon (原始 MSD 模组)
Copyright (c) 2024 Yomi_307 — Yomi's Minecraft Transit Railway (YMTR)
Copyright (c) 2024 zbx1425 — NeoMTR
Copyright (c) 2024 DistrictOfJoban — NeoMTR ProMax（参考实现）

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

### 致谢

- **Yomi_307** — YMTR 分支的制作与维护
- **Jonathan Ho (jonafanho)** — 原版 MTR 模组的创作
- **zbx1425** — NeoMTR 分支
- **DistrictOfJoban** — NeoMTR ProMax（移植参考与集成方案验证）
- **AurLemon / AIDA64S** — 原始 MSD 模组的开发

---

### 相关链接

- [YMTR Modrinth 页面](https://modrinth.com/mod/ymtr)
- [YMTR GitHub 仓库](https://github.com/yomi-china/Yomis-Minecraft-Transit-Railway)
- [原版 MSD GitHub 仓库](https://github.com/AurLemon/MTR-Station-Decoration-Addon)
- MTRBBS 论坛：https://www.mtrbbs.top