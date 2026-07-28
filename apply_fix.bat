@echo off
chcp 65001 >nul
echo ============================================
echo  Batch 1: FACING Import Fix
echo  备份已位于: src_backup_batch1/
echo ============================================

set "JAVA_BASE=E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\common\src\main\java"

echo Scanning for files with FACING references...
set MODIFIED=0

for /r "%JAVA_BASE%" %%f in (*.java) do (
    findstr /m "FACING" "%%f" >nul 2>&1
    if not errorlevel 1 (
        findstr /m "import static net.minecraft.world.level.block.state.properties.BlockStateProperties.FACING" "%%f" >nul 2>&1
        if errorlevel 1 (
            findstr /m "import static net.minecraft.world.level.block.state.properties.BlockStateProperties." "%%f" >nul 2>&1
            if errorlevel 1 (
                set /a MODIFIED+=1
                echo    %%f
                powershell -Command "(Get-Content '%%f') -replace '^(package .*;.*)', '$1`r`nimport static net.minecraft.world.level.block.state.properties.BlockStateProperties.FACING;' | Set-Content '%%f' -Encoding UTF8"
            )
        )
    )
)

echo.
echo Done. %MODIFIED% files updated.
pause