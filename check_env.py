import os

new_dir = r"E:\\AstrBot_Docs\\TUMC\\YMTR_MSD_Port"
print("Contents of new_dir:")
for item in os.listdir(new_dir):
    print(f"  {item}")

base = r"E:\\AstrBot_Docs\\TUMC"
print("\nMSD jars in base:")
for f in os.listdir(base):
    if "MSD" in f.upper():
        print(f"  {f}")

print("\nMTR files in base:")
for f in os.listdir(base):
    if "MTR" in f.upper():
        print(f"  {f}")