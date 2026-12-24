"""Lines that set again every gun of guns*.txt the game no longer has, and load the empty ones: python reguns.py | while read l; do /tmp/f $l; done"""
import subprocess
o = subprocess.run(["/tmp/f", "game", "--file", "lua/foes.lua"], capture_output=True, text=True).stdout
have = dict(x.rsplit(":", 1) for l in o.splitlines() if l.startswith("guns") for x in l[5:].split())
import glob
want = [l.strip() for f in ("guns2.txt", "guns3.txt", "guns4.txt", "guns5.txt") for l in open(f)]
near = lambda c: next((k for k in have if all(abs(int(a) - int(b)) <= 1 for a, b in zip(k.split(","), c.split(",")))), None)
for c in want:
    k = near(c)
    if not k: print(f"paste gun-turret @{c} N force")
for c in want + ["62,-51", "62,-48", "66,-52", "66,-48"]:
    k = near(c)
    if k and int(have[k].strip("fp") or 0) < 8: print(f"carry firearm-magazine 20 in @{c} --name gun-turret")
