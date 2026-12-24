"""solar.py: asks the running game which panels of the strips north of the engines find ground (cliffs, lava) and writes solar.txt; site.py lays what stands there.
A strip: a pole every nine tiles, three panels on each side of it"""
import subprocess
P, Q = [], []
for c in (77, 84, 91, 98, 105, 112, 119):
    for p in (-81, -90, -99, -108, -117):
        P.append(("medium-electric-pole", c, p)); P += [("solar-panel", c + dx, p + dy) for dx in (-2, 2) for dy in (-3, 0, 3)]
    P.append(("medium-electric-pole", c, -75))
for c in range(66, 136, 7):       # the plain south of the wells
    for p in range(14, 60, 9): P.append(("medium-electric-pole", c, p)); P += [("solar-panel", c + dx, p + dy) for dx in (-2, 2) for dy in (-3, 0, 3)]
open("/tmp/solar.lua", "w").write("local s=game.surfaces.vulcanus for i,q in ipairs({" + ",".join('{"%s",%d,%d}' % t for t in P) + "}) do if s.can_place_entity{name=q[1],position={q[2]+.5,q[3]+.5},force='player'} and s.count_entities_filtered{type='entity-ghost',position={q[2]+.5,q[3]+.5},radius=1}==0 then rcon.print(q[1]..' '..q[2]..' '..q[3]) end end")
o = subprocess.run("python -m fk game --sim --folder .game/main --file /tmp/solar.lua".split(), capture_output=True, text=True, cwd="..").stdout
L = [l for l in o.split("\n") if len(l.split()) == 3]; open("solar.txt", "w").write("\n".join(L) + "\n")
print(len(P), "asked", sum("solar" in l for l in L), "panels", sum("pole" in l for l in L), "poles")
