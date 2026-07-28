import time, os

log_file = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\build_final.log"
build_dir = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20"

time.sleep(90)

with open(log_file, "r", encoding="utf-8", errors="replace") as f:
    content = f.read()

print("=== Last lines ===")
for line in content.split("\n")[-25:]:
    if line.strip():
        print(line.strip()[:200])

if "BUILD SUCCESSFUL" in content:
    print("\n✅✅✅ BUILD SUCCESSFUL!")
    libs = os.path.join(build_dir, "fabric", "build", "libs")
    if os.path.exists(libs):
        for f in os.listdir(libs):
            fp = os.path.join(libs, f)
            if os.path.isfile(fp) and os.path.getsize(fp) > 10000:
                print(f"  JAR: {f} ({os.path.getsize(fp)/1024/1024:.2f} MB)")
elif "BUILD FAILED" in content:
    print("\n❌ BUILD FAILED")
    for line in content.split("\n"):
        if "FAILURE:" in line or "BUILD FAILED" in line or ("Could not" in line and "resource" in line):
            print(f"  {line.strip()[:200]}")
else:
    print("\n⏳ Build still running...")