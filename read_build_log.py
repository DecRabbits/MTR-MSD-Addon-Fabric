# Read build log
with open(r"E:\\AstrBot_Docs\\TUMC\\YMTR_MSD_Port\\build_final.log", "r", encoding="utf-16le", errors="replace") as f:
    print(f.read()[-3000:])