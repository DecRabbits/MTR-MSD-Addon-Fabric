@echo off
chcp 65001 >nul
echo ============================================
echo  YMTR_MSD_Port — 主力机构建脚本
echo ============================================

:: 设置 JAVA_HOME（请按实际路径修改）
set JAVA_HOME=C:\Users\tutu\AppData\Local\Programs\Eclipse Adoptium\jdk-17.0.14.7-hotspot
if not exist "%JAVA_HOME%" (
    echo ❌ JAVA_HOME 路径不存在，请手动修改本脚本中的路径
    pause
    exit /b 1
)

:: 进入项目目录
cd /d "%~dp0"
cd MTR-Station-Decoration-Addon-mtr-3.2.2-1.20

:: 配置系统代理（梯子系统代理模式）
set JAVA_TOOL_OPTIONS=-Dhttp.proxyHost=127.0.0.1 -Dhttp.proxyPort=10081 -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=10081

echo [1/3] 清理上次构建缓存...
rmdir /s /q "%USERPROFILE%\.gradle\caches\fabric-loom" 2>nul

echo [2/3] 启动 Gradle 构建...
echo  日志输出至: ..\build_remote.log
echo  预计耗时: 5-10 分钟
echo.

call gradlew.bat build --no-daemon > ..\build_remote.log 2>&1

echo [3/3] 构建完成
echo.
findstr "BUILD" ..\build_remote.log

echo.
if %errorlevel% equ 0 (
    echo ✅ 构建成功! JAR 文件位于:
    echo   fabric\build\libs\
) else (
    echo ❌ 构建失败, 查看日志: ..\build_remote.log
)

pause