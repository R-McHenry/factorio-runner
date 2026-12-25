"""Second game, step 44 (84h). **Raised:** boilers 2 -> 6, steam turbines 2 -> 6, electric drills 10 -> 14 (four on coal): every machine at low power at 84h01 with assembler 3 running, solid fuel for ten hours at most, and the silo to come wants 4 MW more.
The station stands on the coal belt (x 47): a hand, a boiler and a turbine a row, four rows, the boilers hand the water on. Water comes from the refinery's line round the east. Four drills on rich coal feed the belt; what the station leaves goes on to the base."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def station(rows=4):
    b = BP()
    for k in range(rows):
        y = 33+3*k; E(b, "boiler", 49, y, 4, w=2, h=3); E(b, "steam-turbine", 51, y, 4, w=5, h=3); E(b, "inserter", 48, y+1, 12)
    pipes(b, [(11, -20), (15, -20)]); E(b, "pipe-to-ground", 16, -20, 12); E(b, "pipe-to-ground", 18, -20, 4); pipes(b, [(19, -20), (30, -20), (30, 45), (45, 45)]); E(b, "pipe-to-ground", 46, 45, 12); E(b, "pipe-to-ground", 48, 45, 4); pipes(b, [(49, 45), (49, 45)])
    belt(b, [(42, 54), (42, 46), (46, 46)])
    for x, y, d in ((39, 49, 4), (43, 49, 12), (39, 52, 4), (43, 52, 12)): E(b, "electric-mining-drill", x, y, d, w=3, h=3)
    c = [(45, 41), (48, 36), (48, 42), (45, 48), (41, 48), (42, 55)]; poles(b, c, links=[(c[0], c[1]), (c[0], c[2]), (c[3], c[4]), (c[4], c[5])]); return b
def clash(g, b):
    """what stands where the drawing wants to build"""
    t = ",".join(f"{{{e['position']['x']},{e['position']['y']},'{e['name']}'}}" for e in b.ents)
    return g.lua(f"for _,p in pairs{{{t}}} do local box=prototypes.entity[p[3]].collision_box local r=math.max(box.right_bottom.x,box.right_bottom.y) for _,e in pairs(S.find_entities_filtered{{area={{{{p[1]-math.min(r,1)+.05,p[2]-math.min(r,1)+.05}},{{p[1]+math.min(r,1)-.05,p[2]+math.min(r,1)-.05}}}}}}) do if e.type~='resource' and e.type~='spider-leg' and not e.type:find('robot') and e.name~=p[3] then rcon.print(p[3]..' '..p[1]..','..p[2]..' on '..e.name) end end if S.get_tile(p[1],p[2]).collides_with('water_tile') then rcon.print('water '..p[1]..','..p[2]) end end")
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = station(); n = {}
    for e in b.ents: n[e["name"]] = n.get(e["name"], 0)+1
    print(n, "clash:", clash(g, b) or "none", flush=True)
    if len(sys.argv) > 2:
        targets(g, 5, boiler=4, stone_furnace=2, electric_mining_drill=4, pipe=130, transport_belt=30, inserter=20); print("placed", g.paste(b), len(b.ents), flush=True); t = 0
        while int(g.lua("rcon.print(S.count_entities_filtered{name='entity-ghost'})")) and t < 60: g.run(120); t += 1
        targets(g, 5, boiler=0, stone_furnace=0, electric_mining_drill=0, pipe=20, inserter=15); print(g.clock(), g.lua("local t={} for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do t[e.ghost_name]=(t[e.ghost_name] or 0)+1 end rcon.print(serpent.line(t))")); g.run(300)
        print(g.lua("for _,e in pairs(S.find_entities_filtered{name={'boiler','steam-turbine'}}) do local s='' for k,v in pairs(e.get_fluid_contents()) do s=s..k..' '..math.floor(v)..' ' end rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..e.status..' '..s) end")); g.save("s44")
