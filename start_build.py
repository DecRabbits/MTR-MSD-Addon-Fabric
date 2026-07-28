import subprocess, os, sys, time

build_dir = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20"
log_file = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\build_final.log"
java_home = r"C:\Users\Administrator\AppData\Local\Programs\Eclipse Adoptium\jdk-17.0.14.7-hotspot"

env = os.environ.copy()
env["JAVA_HOME"] = java_home

# Clean Gradle caches
for cache in [
    os.path.join(build_dir, ".gradle"),
    os.path.join(os.environ["USERPROFILE"], ".gradle", "caches", "fabric-loom"),
]:
    if os.path.exists(cache):
        import shutil
        shutil.rmtree(cache, ignore_errors=True)
        print(f"Cleaned: {cache}")

print(f"Starting build at: {build_dir}")
sys.stdout.flush()

proc = subprocess.Popen(
    ["cmd.exe", "/c", "gradlew.bat", "build", "--no-daemon"],
    cwd=build_dir,
    stdout=open(log_file, "w", buffering=1),
    stderr=subprocess.STDOUT,
    env=env,
    creationflags=subprocess.CREATE_NO_WINDOW
)

print(f"PID: {proc.pid}")
print(f"Log: {log_file}")
sys.stdout.flush()

# Monitor
start = time.time()
while time.time() - start < 500:
    time.sleep(30)
    
    with open(log_file, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()
    
    last_lines = [l.strip() for l in content.split("\n") if l.strip()]
    if last_lines:
        relevant = [l for l in last_lines if not l.startswith("\t")]
        if relevant:
            print(f"[{int(time.time()-start)}s] {relevant[-1][:150]}")
    
    if "BUILD SUCCESSFUL" in content:
        print("\n✅✅✅ BUILD SUCCESSFUL!")
        for root, dirs, files in os.walk(os.path.join(build_dir, "fabric", "build", "libs")):
            for f in files:
                if f.endswith(".jar") and "dev" not in f:
                    print(f"  JAR: {os.path.join(root, f)}")
        break
    elif "BUILD FAILED" in content:
        print(f"\n❌ BUILD FAILED [{int(time.time()-start)}s]")
        for l in content.split("\n"):
            if "FAILURE:" in l or "BUILD FAILED" in l or "Could not" in l:
                print(f"  {l.strip()[:200]}")
        break
    
    r = subprocess.run(["tasklist", "/fi", f"PID eq {proc.pid}"], capture_output=True, text=True)
    if str(proc.pid) not in r.stdout:
        print(f"  [PID {proc.pid} exited]")
        break

print(f"\nMonitor finished: {int(time.time()-start)}s")