"""guard.py: the first guard: clumps of four turrets where the smoke meets the nests' roads, filled once by robots. The ammunition line takes over later."""
from blue import *
AT = [(-64, 14), (-64, 44), (-60, 78), (-30, 94), (0, 92), (-46, -8), (0, -60), (34, -58), (66, -46), (96, -10), (95, 22), (70, 66)]
def guard(w):
    out = []
    with w.stage("guard"):
        for x, y in AT:
            for dx in (0, 3):
                for dy in (0, 3):
                    c = [(x + dx + a, y + dy + b) for a in (-1, 0) for b in (-1, 0)]
                    if any(k in w.hard or k in w.at for k in c): print("  no turret at", c); continue
                    w.put("gun-turret", x + dx, y + dy); out.append((x + dx, y + dy))
    return out
if __name__ == "__main__":
    w = all_blue(); t = guard(w); w.write(); recap(w); fasthands(w)
    open("guard.inc", "w").write("\n".join(["g: paste out/guard.fkp @0,0 ghosts", "when built g and have firearm-magazine >= 300"] + [f"carry firearm-magazine 6 in @{x},{y} --name gun-turret" for x, y in t]) + "\n")
    print(len(t))
