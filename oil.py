"""oil.plan from oil.in: the upgrades' cells filled in."""
import design as D
def up(stage, kind): return "\n".join(f"  upgrade @{e.x + 1},{e.y + 1} {D.AM1} {D.AM2}" for e in D.w.ents if e.stage == stage and e.name == D.AM1 and e.attrs.get("recipe") in kind)
t = open("oil.in").read().replace("{RED2}", up("red", ("automation-science-pack",)) + "\n" + up("red1b", ("automation-science-pack",)))
def slow(stage, kind, n=3):
    c = [(e.x + 1, e.y + 1) for e in D.w.ents if e.stage == stage and e.name == D.AM1 and e.attrs.get("recipe") in kind]; out = []
    for i in range(0, len(c), n): out += [f"  when have {D.AM2} >= {len(c[i:i + n])}"] + [f"  upgrade @{x},{y} {D.AM1} {D.AM2}" for x, y in c[i:i + n]] + ["  at +20s"]
    return "\n".join(out)
t = t.replace("{GREEN2}", slow("green", ("inserter", "electronic-circuit", "iron-gear-wheel", "copper-cable")) + "\n" + slow("green", ("logistic-science-pack",)))
t = t.replace("{NORTH2}", "\n".join([slow("rc", (D.RC,)), slow("blue", ("chemical-science-pack",)), slow("ec", ("copper-cable", D.C_)), slow("engines", ("engine-unit",)), slow("ec2", ("copper-cable", D.C_))]))
t = t.replace("{GUNS}", "\n".join(f"  carry firearm-magazine 10 in @{x},{y}" for x, y in D.GUNS))
mod = [(e.x + 1, e.y + 1) for e in D.w.ents if e.stage == "rc" and e.attrs.get("recipe") == D.RC] + [(6, -10), (11, -10), (16, -10)]
q = []
g = [f"  when made speed-module >= {2 * i + 2}\n  carry speed-module 2 in @{x},{y}" for i, (x, y) in enumerate(mod)]
t = t.replace("{MODULES}", "\n".join(g) + "\n  when built pu and have speed-module >= 4\n  carry speed-module 2 in @35,-74\n  carry speed-module 2 in @41,-74\n  when built sb and have speed-module >= 2\n  carry speed-module 2 in @53,-28\n  when built si and have speed-module >= 4\n  carry speed-module 4 in @62,-28")
from opening import spider_track
L = "transport-belt=150 inserter=40 long-handed-inserter=30 stone-furnace=12 small-electric-pole=20 underground-belt=6 splitter=2 pipe-to-ground=10"
t = t.replace("{SPIDER}", spider_track([(32.1, 80, L)], 10) + "\n" + spider_track([(80, 150, L)], 30))
import hashlib, re
t = re.sub(r'(  at \+20s\n)+(?=\])', '', t)      # a wait nothing waits on is refused
op = open("opening.plan").read(); h = hashlib.md5(op.encode())
for f in re.findall(r"out/\w+\.fkp", op): h.update(open(f, "rb").read())
h.update(open("sp.lua", "rb").read())
t = t.replace("from rg\n", f'from rg\nwarn "opening {h.hexdigest()[:12]}"\n', 1)      # a checkpoint of another opening must not be taken for this one's
open("oil.plan", "w").write("# written by oil.py from oil.in\n" + t)
