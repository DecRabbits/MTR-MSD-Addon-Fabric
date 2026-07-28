@echo off
chcp 65001 >nul
echo ============================================
echo  YMTR_MSD_Port Build Script
echo ============================================

cd /d "%~dp0src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20"

set JAVA_TOOL_OPTIONS=-Dhttp.proxyHost=127.0.0.1 -Dhttp.proxyPort=10081 -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=10081 -Djava.net.preferIPv4Stack=true

echo Cleaning loom cache...
if exist "%USERPROFILE%\.gradle\caches\fabric-loom" rmdir /s /q "%USERPROFILE%\.gradle\caches\fabric-loom"

echo Starting Gradle build...
echo Log: %CD%\..\..\build_log.txt

call gradlew.bat build --no-daemon > ..\..\build_log.txt 2>&1

echo.
echo ============ RESULT ============
findstr /i "BUILD" ..\..\build_log.txt
echo ================================
echo.
echo If BUILD SUCCESSFUL, JAR at:
echo   fabric\build\libs\
echo.
pause