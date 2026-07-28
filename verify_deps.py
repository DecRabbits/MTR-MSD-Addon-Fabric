import os

# Check local_deps
local_deps = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\local_deps"
print(f"Checking: {local_deps}")
if os.path.exists(local_deps):
    for f in os.listdir(local_deps):
        sz = os.path.getsize(os.path.join(local_deps, f)) / 1024 / 1024
        print(f"  {f}: {sz:.1f} MB")
else:
    print("  Directory does not exist!")

# Check TUMC level local_deps
tumc_deps = r"E:\AstrBot_Docs\TUMC\local_deps"
print(f"\nChecking: {tumc_deps}")
if os.path.exists(tumc_deps):
    for f in os.listdir(tumc_deps):
        sz = os.path.getsize(os.path.join(tumc_deps, f)) / 1024 / 1024
        print(f"  {f}: {sz:.1f} MB")
else:
    print("  Directory does not exist!")

# Check loom cache
loom_dir = os.path.join(os.environ['USERPROFILE'], '.gradle', 'caches', 'fabric-loom', '1.20.1')
print(f"\nChecking: {loom_dir}")
if os.path.exists(loom_dir):
    for f in sorted(os.listdir(loom_dir)):
        sz = os.path.getsize(os.path.join(loom_dir, f)) / 1024 / 1024
        print(f"  {f}: {sz:.1f} MB")
else:
    print("  Directory does not exist!")