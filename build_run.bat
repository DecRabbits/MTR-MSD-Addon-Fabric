@echo off
chcp 65001 >nul
cd /d "E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20"

:: Download client.jar
echo Downloading Minecraft client.jar...
powershell -Command "$d='C:\Users\Administrator\.gradle\caches\fabric-loom\1.20.1'; md $d -Force 2>$null; (New-Object Net.WebClient).DownloadFile('https://bmclapi2.bangbang93.com/version/1.20.1/client', \"$d\minecraft-client.jar\")"
echo Client OK

:: Download server.jar
echo Downloading Minecraft server.jar...
powershell -Command "$d='C:\Users\Administrator\.gradle\caches\fabric-loom\1.20.1'; (New-Object Net.WebClient).DownloadFile('https://bmclapi2.bangbang93.com/version/1.20.1/server', \"$d\minecraft-server.jar\")"
echo Server OK

:: Run build
set JAVA_HOME=C:\Users\Administrator\AppData\Local\Programs\Eclipse Adoptium\jdk-17.0.14.7-hotspot
echo Starting Gradle build...
call gradlew.bat build --no-daemon
echo BUILD EXIT CODE: %errorlevel%
pause