"""oil.plan from oil.in: the upgrades' cells filled in."""
import design as D
def up(stage, kind): return "\n".join(f"  upgrade @{e.x + 1},{e.y + 1} {D.AM1} {D.AM2}" for e in D.w.ents if e.stage == stage and e.name == D.AM1 and e.attrs.get("recipe") in kind)
import os; OIL = os.environ.get("OIL", "oil")
t = open(OIL + ".in").read()
def slow(stage, kind, n=3):
    c = [(e.x + 1, e.y + 1) for e in D.w.ents if e.stage == stage and e.name == D.AM1 and e.attrs.get("recipe") in kind]; out = []
    for i in range(0, len(c), n): out += [f"  when have {D.AM2} >= {len(c[i:i + n])}"] + [f"  upgrade @{x},{y} {D.AM1} {D.AM2}" for x, y in c[i:i + n]] + ["  at +20s"]
    return "\n".join(out)
import re
t = re.sub(r"\{GUNS(\d?):?(\d*)\}", lambda m: "\n".join(f"  carry firearm-magazine {m[2] or 10} in @{x},{y}" for x, y in {"": D.GUNS, "2": D.GUNS2, "3": D.GUNS3, "4": D.GUNS4}[m[1]]), t)
from opening import spider_track
L = "transport-belt=150 inserter=40 long-handed-inserter=30 stone-furnace=12 small-electric-pole=20 underground-belt=6 splitter=2 pipe-to-ground=10"
t = t.replace("{SPIDER}", spider_track([(32.1, 80, L)], 10) + "\n" + spider_track([(80, 150, L)], 30))
up = "[ # second-tier assemblers and speed modules, given out as they are made\n  when research automation-2 and made assembling-machine-2 >= 3\n" + "\n".join(f"  at +{n}s\n  game --file up.lua keep=0" for n in [1] + [20] * 160 + [30] * 120) + "\n]"
t = t.replace("{UP23}", up.replace("up.lua", "up23.lua")).replace("{UP21}", up.replace("up.lua", "up21.lua")).replace("{UP19}", up.replace("up.lua", "up19.lua")).replace("{UP7}", up.replace("up.lua", "up7.lua")).replace("{UP}", up)
import hashlib, re
t = re.sub(r'(  at \+20s\n)+(?=\])', '', t)      # a wait nothing waits on is refused
op = open("opening.plan").read(); h = hashlib.md5(op.encode())
for f in re.findall(r"out/(?!boil|power1)\w+\.fkp", op): h.update(open(f, "rb").read())
h.update(open("sp.lua", "rb").read())
t = t.replace("from rg\n", f'from rg\nwarn "opening {h.hexdigest()[:12]}"\n', 1)      # a checkpoint of another opening must not be taken for this one's
open(OIL + ".plan", "w").write("# written by oil.py from oil.in\n" + t)
