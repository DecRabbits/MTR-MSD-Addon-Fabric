import os, shutil

desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
loom_dir = os.path.join(os.environ['USERPROFILE'], '.gradle', 'caches', 'fabric-loom', '1.20.1')
os.makedirs(loom_dir, exist_ok=True)

mapping = [('client.jar', 'minecraft-client.jar'), ('server.jar', 'minecraft-server.jar')]
results = []

for src_name, dst_name in mapping:
    src = os.path.join(desktop, src_name)
    dst = os.path.join(loom_dir, dst_name)
    if os.path.exists(src):
        shutil.copy2(src, dst)
        sz = os.path.getsize(dst) / 1024 / 1024
        results.append(f'  {src_name} -> {dst_name}: {sz:.1f} MB OK')
    else:
        results.append(f'  {src_name} not found on desktop')

print('Copy results:')
for r in results:
    print(r)

print()
print(f'Loom cache ({loom_dir}):')
for f in sorted(os.listdir(loom_dir)):
    sz = os.path.getsize(os.path.join(loom_dir, f)) / 1024 / 1024
    print(f'  {f}: {sz:.1f} MB')