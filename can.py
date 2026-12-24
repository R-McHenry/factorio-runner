"""can.py LAYOUT... : asks a game folder (.game/look) whether the bare ground takes each piece of out/LAYOUT.fkp"""
import subprocess, sys
D = {"N": 0, "E": 4, "S": 8, "W": 12}
for L in sys.argv[1:]:
    w = []
    for r in open(f"challenge/out/{L}.fkp"):
        f = r.split()
        if f and f[0] == "e": w.append(f"{f[2]},{f[3]},{D.get(f[4], 0) if len(f) > 4 else 0}")
    for i in range(0, len(w), 300):
        o = subprocess.run([sys.executable, "-m", "fk", "game", "--file", "challenge/lua/can.lua", *w[i:i + 300], "--sim", "--folder", ".game/look"], capture_output=True, text=True)
        print(L, o.stdout.strip(), o.stderr.strip()[-300:])
