import requests, os

local_deps = r"E:\AstrBot_Docs\TUMC\YMTR_MSD_Port\src\MTR-Station-Decoration-Addon-mtr-3.2.2-1.20\local_deps"
os.makedirs(local_deps, exist_ok=True)

files = {
    "fabric-api-0.92.11+1.20.1.jar": "https://cdn.modrinth.com/data/P7dR8mSH/versions/xhLT3C5f/fabric-api-0.92.11%2B1.20.1.jar",
}

for name, url in files.items():
    dest = os.path.join(local_deps, name)
    if os.path.exists(dest) and os.path.getsize(dest) > 100000:
        print(f"SKIP {name}")
        continue
    print(f"DL {name}...")
    r = requests.get(url, timeout=120, stream=True)
    with open(dest, "wb") as f:
        for chunk in r.iter_content(65536):
            if chunk:
                f.write(chunk)
    print(f"OK {os.path.getsize(dest)/1024/1024:.1f} MB")

print("---")
for f in os.listdir(local_deps):
    print(f"  {f}: {os.path.getsize(os.path.join(local_deps, f))/1024:.1f} KB")