import time, os

log_file = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\build_output.log"
time.sleep(60)

if os.path.exists(log_file):
    with open(log_file, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()
    
    lines = content.split('\n')
    key_lines = [l for l in lines if l.strip() and not l.startswith('\t') and 'at ' not in l[:3]]
    
    print(f"Total lines: {len(lines)}")
    for l in key_lines[-10:]:
        print(f"  {l.strip()[:200]}")
    
    if 'BUILD SUCCESSFUL' in content:
        print("\n✅✅✅ BUILD SUCCESSFUL!")
    elif 'BUILD FAILED' in content:
        print("\n❌ BUILD FAILED")
else:
    print("Log file does not exist")