# Monitor script - reads the background build log
import time, os

log_path = r"C:\Users\Administrator\AppData\Local\Temp\.astrbot\shell\astrbot_shell_stdout_ae40dcc4.log"

for i in range(10):
    time.sleep(30)
    if not os.path.exists(log_path):
        print(f"[{i*30+30}s] Log not found yet")
        continue
    
    with open(log_path, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()
    
    lines = [l.strip() for l in content.split('\n') if l.strip() and not l.startswith('\t')]
    
    if lines:
        print(f"[{i*30+30}s] {lines[-1][:200]}")
    
    if 'BUILD SUCCESSFUL' in content:
        print("\n✅✅✅ BUILD SUCCESSFUL!")
        break
    elif 'BUILD FAILED' in content:
        print("\n❌ BUILD FAILED")
        for l in content.split('\n'):
            if 'FAILURE:' in l or 'Could not' in l or 'BUILD FAILED' in l:
                print(f"  {l.strip()}")
        break
    
    # Check process
    import subprocess
    r = subprocess.run(['tasklist', '/fi', 'PID eq 10304'], capture_output=True, text=True)
    if '10304' not in r.stdout:
        print(f"    [Process 10304 exited]")
        for l in lines[-5:]:
            print(f"  {l}")
        break

print(f"\nMonitor finished at {int(time.time())}s")