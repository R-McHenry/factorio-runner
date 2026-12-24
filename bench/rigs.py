"""Bench only: draws a bare hull (data), flies several side by side in one private game with free rounds, power and fuel, and says how each held.
   Nothing here is impact-proof but the pipes behind the engines (an infinity chest is, and shields what stands behind it: the first runs were worth nothing).
   fly(bench, ships, know, seconds, step) -> list of rows. Each ship: dict(name, at, tiles, ents[(name,x,y,dir,quality,extra)])"""
import json, os, subprocess, sys
ROOT = "/home/runner/factorio-toolkit"
N, NE, E, SE, S, SW, W, NW = 0, 2, 4, 6, 8, 10, 12, 14
BUILD = r'''
local F=game.forces.player local D=helpers.json_to_table([==[%s]==])
if D.fresh then for _,p in pairs(F.platforms) do p.destroy(1) end F.research_all_technologies() for k,v in pairs(D.know) do local t=F.technologies[k] if v==false then t.researched=false else t.level=v+1 end end end
for _,d in ipairs(D.ships) do
 local p=F.create_space_platform{name=d.name,planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack() local s=p.surface
 local t={} for _,r in ipairs(d.rects) do for x=r[1],r[3] do for y=r[2],r[4] do t[#t+1]={name="space-platform-foundation",position={x,y}} end end end s.set_tiles(t)
 local bad={} local ROCK={"metallic","carbonic","oxide","promethium"}
 for _,a in ipairs(d.ents) do local x=a[6] or {} local e=s.create_entity{name=a[1],position={a[2],a[3]},direction=a[4],force=F,quality=a[5]}
  if not e then bad[a[1]]=(bad[a[1]] or 0)+1 else
   if x.aim then local i=1 for _,z in ipairs(x.aim) do for _,k in ipairs(ROCK) do e.set_priority_target(i,z.."-"..k.."-asteroid") i=i+1 end end e.ignore_unprioritised_targets=true end
   if x.item then e.get_inventory(1).insert{name=x.item,count=5000} end
   if x.chunk then e.set_filter(1,x.chunk) end
   if x.pipe then e.set_infinity_pipe_filter{name=x.pipe,percentage=x.fill or 1,mode="exactly"} end
   if a[1]=="electric-energy-interface" then e.power_production=1e9 e.electric_buffer_size=1e10 e.energy=1e10 end
  end end
 local h=p.hub.get_inventory(1) for k,v in pairs(d.hold) do h.insert{name=k,count=v} end
 p.schedule={current=1,records={{station="shattered-planet",wait_conditions={{type="inactivity",compare_type="and",ticks=3600}}}}} p.paused=false
 p.space_connection="solar-system-edge-shattered-planet" p.distance=d.at
 if next(bad) then rcon.print("REFUSED "..d.name.." "..serpent.line(bad)) end
end'''
LOOK = r'''
local F=game.forces.player local o={}
for _,p in pairs(F.platforms) do local s=p.surface local r={name=p.name} o[#o+1]=r
 if not (s and p.hub) then r.lost=true else local st=F.get_item_production_statistics(s)
 for _,e in pairs(s.find_entities_filtered{name="steel-chest"}) do local i=e.get_inventory(1) local c=i[1] if c.valid_for_read then i.insert{name=c.name,count=5000} end end
 r.d=p.distance r.v=p.speed*60 r.w=p.weight/200-200 r.hub=p.hub.health r.tick=game.tick
 for _,n in ipairs{"railgun-turret","gun-turret","laser-turret","thruster","rocket-turret"} do r[n]=s.count_entities_filtered{name=n} end
 r.rounds=st.get_output_count("railgun-ammo") r.mags=st.get_output_count("uranium-rounds-magazine")+st.get_output_count("piercing-rounds-magazine") r.rockets=st.get_output_count("rocket")+st.get_output_count("explosive-rocket") r.floor=p.hub.get_item_count("space-platform-foundation") r.rep=st.get_output_count("repair-pack")
 local n=0 for _,e in pairs(s.find_entities_filtered{type="asteroid",area={{-300,-20},{300,20}}}) do n=n+1 end r.near=n end end
rcon.print(helpers.table_to_json(o))'''
def fk(*w):
    r = subprocess.run([sys.executable, "-m", "fk", *w], cwd=ROOT, capture_output=True, text=True); return (r.stdout + r.stderr).strip()
def lua(bench, text, tag=""):
    f = f"/tmp/{bench}{tag}.lua"; open(f, "w").write(text); return fk("game", "--file", f, "x", "--sim", "--folder", f".game/{bench}")
def fly(bench, ships, know, secs=60, step=20):
    for i, s in enumerate(ships):
        r = lua(bench, BUILD % json.dumps(dict(fresh=(i == 0), know=know, ships=[s])))
        if "REFUSED" in r: print(bench, r[:300])
    rows = {}
    for t in range(step, secs + 1, step):
        fk("sim", "run", f"{step}s", "--folder", f".game/{bench}")
        for r in json.loads(lua(bench, LOOK, "look").splitlines()[0]):
            if not r.get("lost"): rows.setdefault(r["name"], []).append(r)
            else: rows.setdefault(r["name"], []).append(None)
    out = []
    for s in ships:
        q = rows.get(s["name"], [])
        good = [x for x in q if x]; a = good[-1] if good else {}
        lost = (len(good) < len(range(step, secs + 1, step)))
        g0 = sum(1 for e in s["ents"] if e[0] == "railgun-turret")
        out.append(f'{s["name"]:34} {"LOST@%ds" % (len(good)*step) if lost else "held":9} v {a.get("v",0):4.0f} rail {a.get("railgun-turret",0)}/{g0} gun {a.get("gun-turret",0)} thr {a.get("thruster",0)} tiles {a.get("w",0):.0f} floor-left {a.get("floor",0)} rounds/s {a.get("rounds",0)/max(1,len(good)*step):.1f} mags/s {a.get("mags",0)/max(1,len(good)*step):.1f} rkt/s {a.get("rockets",0)/max(1,len(good)*step):.1f} rep {a.get("rep",0)} km/round {4e6*(a.get("d",0)-s["at"])/max(1,a.get("rounds",1)):.1f}')
    return out
class Ship:
    def __init__(s, name, at, **hold):
        s.name, s.at, s.rects, s.ents = name, at, [], []; s.hold = {"space-platform-foundation": 1000, "repair-pack": 200, **hold}
    def floor(s, x0, y0, x1, y1): s.rects.append([x0, y0, x1, y1])
    def put(s, n, x, y, d=0, q="normal", **k): s.ents.append([n, x, y, d, q, k])
    def rail(s, x, y, d=N, q="legendary", aim=None):
        """a railgun with its middle at x,y looking N, E or W, its hand and chest behind it"""
        s.put("railgun-turret", x, y, d, q, **({"aim": aim} if aim else {}))
        dx, dy = {N: (0, 1), E: (-1, 0), W: (1, 0), S: (0, -1)}[d]
        s.put("bulk-inserter", x + 3 * dx, y + 3 * dy, {N: 8, E: 12, W: 4, S: 0}[d]); s.put("steel-chest", x + 4 * dx, y + 4 * dy, item="railgun-ammo")
    def gun(s, x, y, q="legendary", mag="uranium-rounds-magazine", aim=("medium", "small")):
        s.put("gun-turret", x, y, 0, q, aim=list(aim)); s.put("inserter", x - .5, y + 1.5, 8); s.put("steel-chest", x - .5, y + 2.5, item=mag)
    def engines(s, n, x0, x1, y, q="legendary", fill=1):
        w = x1 - x0 + 1
        for i in range(n):
            x = int(x0 + (i + .5) * w / n) if n > 1 else 0
            s.put("thruster", x, y + 2.5, 0, q)
            s.put("infinity-pipe", x + 2.5, y + 2.5, pipe="thruster-fuel", fill=fill); s.put("infinity-pipe", x - 2.5, y + 2.5, pipe="thruster-oxidizer", fill=fill)
    def power(s, x, y): s.put("electric-energy-interface", x, y)
    def data(s): return dict(name=s.name, at=s.at, rects=s.rects, ents=s.ents, hold=s.hold)
def engine_block(s, n, x0, y0, q="legendary", fill=1.0, bench=True):
    """n thrusters edge to edge from column x0, every second one two rows lower. A (upper) and B (lower) in turn: A hands its fuel east to B,
    B its oxidizer east to the next A; the notch over each B lets A's oxidizer in at its left cell and the next A's fuel at its right cell.
    Rows: y0 fuel main, y0+1 only risers, y0+2 oxidizer main (it dives under the fuel risers), y0+3.. thrusters. n odd: ends on an A."""
    q0 = "normal"; x1 = x0 + 4 * n - 1; s.floor(x0, y0, x1, y0 + 4)
    fuel, ox, ptg = set(), set(), []
    for i in range(n):
        a = x0 + 4 * i; low = i % 2; cy = y0 + 5 + 2 * low
        s.floor(a, y0 + 5, a + 3, cy + 2); s.put("thruster", a + 2, cy + .5, 0, q)
        if low:
            ox |= {(a, y0 + 3)}; fuel |= {(a + 3, y0 + 3)}
    fcols = {x for x, y in fuel}
    e = y0 + 3 if n % 2 else y0 + 5                 # the last one's oxidizer comes by a cell of its own east of it
    s.floor(x1 + 1, y0, x1 + 1, e); ox |= {(x1 + 1, y) for y in range(y0 + 2, e + 1)}
    # the first A has no notch on its west: its fuel comes by a cell of its own west of it, its oxidizer by the notch on its east
    s.floor(x0 - 1, y0, x0 - 1, y0 + 3); fuel |= {(x0 - 1, y0 + 3)}; fcols |= {x0 - 1}
    for x in fcols: fuel |= {(x, y0 + 2), (x, y0 + 1)}
    for x in range(x0 - 1, x1 + 1): fuel.add((x, y0))
    for x in range(x0, x1 + 1):
        if x in fcols: continue
        if x + 1 in fcols and x + 1 < x1: ptg.append((x, 12 if True else 0))
        elif x - 1 in fcols and x - 1 > x0 - 1: ptg.append((x, 4))
        else: ox.add((x, y0 + 2))
    for x, y in fuel | ox: s.put("pipe", x + .5, y + .5)
    for x, d in ptg: s.put("pipe-to-ground", x + .5, y0 + 2.5, d)
    if bench:                                    # endless fluid, at the fore side of the mains
        for x in range(x0 + 1, x1, 12):
            s.floor(x, y0 - 1, x, y0 - 1); s.put("infinity-pipe", x + .5, y0 - .5, pipe="thruster-fuel", fill=fill)
        for x in range(x0 + 2, x1 - 2, 8):
            if (x, y0 + 2) in ox: s.ents = [e for e in s.ents if not (e[0] == "pipe" and e[1] == x + .5 and e[2] == y0 + 2.5)]; s.put("infinity-pipe", x + .5, y0 + 2.5, pipe="thruster-oxidizer", fill=fill)
    return y0 + 9
