"""Second game, step 48 (105h): the far iron field in the west, 364,000 ore, up to 5,000 a tile. A belt of 135 tiles along y 80 joins the west branch; the spider lays it in stages. Drills: those that stand dry at home move over, no more in number.
48_west.py GAME [lay]"""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
from brain import *
Y = 80; X0, X1 = -153, -24
POLES = [(-22, 75)]+[(x, Y-1) for x in range(-29, -146, -9)]+[(-145, Y+1), (-151, Y-1)]
def drills(): return [(-148, 77, 8), (-148, 81, 0), (-145, 77, 8), (-145, 81, 0)]
def west():
    b = BP(); belt(b, [(X0, Y), (X1, Y)]); poles(b, POLES, links=list(zip(POLES, POLES[1:]))); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = west(); n = {}
    for e in b.ents: n[e["name"]] = n.get(e["name"], 0)+1
    b.check(); t = ",".join(f"{{{e['position']['x']},{e['position']['y']},'{e['name']}'}}" for e in b.ents)
    print(n, g.lua(f"for _,p in pairs{{{t}}} do local s='' for _,e in pairs(S.find_entities_filtered{{position={{p[1],p[2]}},radius=.4}}) do if e.type~='resource' and e.type~='spider-leg' and not e.type:find('robot') then s=s..e.name..' ' end end if S.get_tile(p[1],p[2]).name:find('water') then s=s..'WATER' end if s~='' then rcon.print(p[3]..' '..p[1]..','..p[2]..' '..s) end end") or "way free", flush=True)
    if len(sys.argv) > 2:
        # the drill that is dry on coal and the weakest at home go along; two out of stock would raise the limit
        dry = int(g.lua("local n=0 for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill'}) do if e.status==defines.entity_status.no_minable_resources or (e.position.x==-15.5 and e.position.y==73.5) then e.order_deconstruction(F) n=n+1 end end rcon.print(n)")); print("drills to move", dry)
        targets(g, 5, transport_belt=30, medium_electric_pole=0); print("aboard", fetch(g, {"transport-belt": 135, "medium-electric-pole": 17, "electric-mining-drill": 4}, 900), g.clock(), flush=True); g.paste(b)
        for x in (-38, -70, -102, -134, -146):
            spid(g, "go", f"{x},84"); print(x, g.until(f"S.count_entities_filtered{{name='entity-ghost',area={{{{{x-14},70}},{{{x+22},90}}}}}}==0", 900, 5, "stage"), g.clock(), flush=True)
        for x, y, d in drills()[:dry]: q = BP(); E(q, "electric-mining-drill", x, y, d, w=3, h=3); g.paste(q)
        print("drills", g.until("S.count_entities_filtered{name='entity-ghost',area={{-170,60},{-120,100}}}==0", 600, 5, "drills"), g.clock()); spid(g, "go", "14,4"); g.save("s48")
