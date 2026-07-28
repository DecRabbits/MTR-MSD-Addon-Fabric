@echo off
chcp 65001 >nul

:: Get project path
set PROJECT_DIR=E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20
set LOG_FILE=E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\build_final.log

:: Set Java
set JAVA_HOME=C:\Users\Administrator\AppData\Local\Programs\Eclipse Adoptium\jdk-17.0.14.7-hotspot

:: Pre-download Minecraft JARs
echo === Pre-downloading Minecraft assets ===
set LOOM_DIR=%USERPROFILE%\.gradle\caches\fabric-loom\1.20.1
mkdir "%LOOM_DIR%" 2>nul

if not exist "%LOOM_DIR%\minecraft-client.jar" (
    echo Downloading minecraft-client.jar from BMCLAPI...
    powershell -Command "(New-Object Net.WebClient).DownloadFile('https://bmclapi2.bangbang93.com/version/1.20.1/client', '%LOOM_DIR%\minecraft-client.jar')"
    echo Client OK
)
if not exist "%LOOM_DIR%\minecraft-server.jar" (
    echo Downloading minecraft-server.jar from BMCLAPI...
    powershell -Command "(New-Object Net.WebClient).DownloadFile('https://bmclapi2.bangbang93.com/version/1.20.1/server', '%LOOM_DIR%\minecraft-server.jar')"
    echo Server OK
)

:: Run build
echo.
echo === Starting Gradle build ===
cd /d "%PROJECT_DIR%"
call gradlew.bat build --no-daemon > "%LOG_FILE%" 2>&1

echo.
echo === Build complete ===
findstr /c:"BUILD SUCCESSFUL" /c:"BUILD FAILED" "%LOG_FILE%"
echo.
echo Full log: %LOG_FILE%
pause