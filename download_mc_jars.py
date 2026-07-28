import requests, os

loom_dir = os.path.join(os.environ['USERPROFILE'], '.gradle', 'caches', 'fabric-loom', '1.20.1')
os.makedirs(loom_dir, exist_ok=True)

print("Downloading minecraft-client.jar...")
r = requests.get('https://bmclapi2.bangbang93.com/version/1.20.1/client', timeout=180)
with open(os.path.join(loom_dir, 'minecraft-client.jar'), 'wb') as f:
    f.write(r.content)
print(f"  OK {len(r.content)/1024/1024:.1f} MB")

print("Downloading minecraft-server.jar...")
r = requests.get('https://bmclapi2.bangbang93.com/version/1.20.1/server', timeout=180)
with open(os.path.join(loom_dir, 'minecraft-server.jar'), 'wb') as f:
    f.write(r.content)
print(f"  OK {len(r.content)/1024/1024:.1f} MB")

print("\nCache:")
for f in os.listdir(loom_dir):
    sz = os.path.getsize(os.path.join(loom_dir, f))
    print(f"  {f}: {sz/1024/1024:.1f} MB")