"""BENCH: the whole ship on its own production. python works.py AT1,AT2 STEP COUNT [limit km/s ...]: a bench a start, all in parallel.
   Lent by script on the bench only: the first charge of the power net, the coolant and the fusion cells, the hub's first stock."""
import sys, os; sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "../ship")]
from fit import *; import ship as S
from concurrent.futures import ThreadPoolExecutor as TP
STOCK = {"iron-ore": 400, "copper-ore": 150, "carbon": 400, "sulfur": 400, "ice": 300, "calcite": 200, "railgun-ammo": 300, "explosive-rocket": 2000, "firearm-magazine": 800,
         "space-platform-foundation": 3500, "repair-pack": 3000, "turbo-transport-belt": 600, "pipe": 400, "pipe-to-ground": 100, "turbo-underground-belt": 10, "turbo-splitter": 10}
SPARE = {"thruster": 40, "railgun-turret": 130, "rocket-turret": 40, "gun-turret": 100, "bulk-inserter": 150, "fast-inserter": 50, "stack-inserter": 50, "asteroid-collector": 100, "beacon": 40, "speed-module-3": 150, "productivity-module-3": 100, "efficiency-module-3": 10, "fusion-generator": 15, "fusion-reactor": 4,
         "assembling-machine-3": 50, "crusher": 20, "foundry": 60, "stone-wall": 4000, "substation": 50, "pump": 10, "long-handed-inserter": 10, "chemical-plant": 10, "cryogenic-plant": 10, "solar-panel": 10}
STOCK |= {"fluoroketone-cold-barrel": 200, "fusion-power-cell": 50}
START = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end local s=p.surface local h=p.hub
for k,v in pairs(helpers.json_to_table('%s')) do local c=h.get_inventory(1).insert{name=k,count=v,quality="legendary"} if c<v then rcon.print("wires no room for "..k..": "..(v-c)) end end
for _,e in pairs(s.find_entities_filtered{name="fusion-reactor"}) do e.get_fuel_inventory().insert{name="fusion-power-cell",count=50} e.insert_fluid{name="fluoroketone-cold",amount=1000} end
for _,e in pairs(s.find_entities_filtered{name="cryogenic-plant"}) do pcall(function() e.insert_fluid{name="fluoroketone-hot",amount=1000} end) end
local hw=h.get_wire_connector(defines.wire_connector_id.circuit_red,true) local far=0
local subs=s.find_entities_filtered{name="substation"} local done={h}
while #subs>0 do local bi,bj,bd for i,a in ipairs(subs) do for j,b in ipairs(done) do local d=(a.position.x-b.position.x)^2+(a.position.y-b.position.y)^2 if not bd or d<bd then bi,bj,bd=i,j,d end end end
 local a,b=subs[bi],done[bj] if not a.get_wire_connector(1,true).connect_to(b.get_wire_connector(1,true)) then far=far+1 end done[#done+1]=a table.remove(subs,bi) end
for _,e in pairs(s.find_entities_filtered{name="pump"}) do local bb,bd for _,b in ipairs(done) do local d=(e.position.x-b.position.x)^2+(e.position.y-b.position.y)^2 if not bd or d<bd then bb,bd=b,d end end
 if not e.get_wire_connector(1,true).connect_to(bb.get_wire_connector(1,true)) then far=far+1 end
 local c=e.get_or_create_control_behavior() c.circuit_enable_disable=true c.circuit_condition={first_signal={type="virtual",name="signal-V"},comparator="<",constant=%d} end
h.get_or_create_control_behavior().read_speed=true rcon.print("wires too long: "..far)
local b=s.find_entities_filtered{type="beacon"}[1] local e=s.create_entity{name="electric-energy-interface",position={%s},force="player"} if e then e.power_production=%s e.power_usage=0 e.electric_buffer_size=3e9 e.energy=3e9 end'''
STAT = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end if not (p and p.hub) then rcon.print("LOST") return end local s=p.surface local n={} for k,v in pairs(defines.entity_status) do n[v]=k end
local o={} for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","fusion-generator","fusion-reactor","thruster","pump","asteroid-collector","beacon"}}) do local ok,r=pcall(function() return e.get_recipe() end) local k=e.name..(ok and r and (":"..r.name) or "").." "..(n[e.status] or e.status) o[k]=(o[k] or 0)+1 end
local t={} for k,v in pairs(o) do t[#t+1]=k.." x"..v end table.sort(t) rcon.print(table.concat(t,"\n"))
local co={} for _,e in pairs(s.find_entities_filtered{name="asteroid-collector"}) do local a=0 for i=1,3 do local v=e.get_inventory(i) if v then a=a+v.get_item_count() end end co[#co+1]=math.floor(e.position.y)..":"..a end rcon.print("chunks held "..table.concat(co," "))
for _,e in pairs(s.find_entities_filtered{name="crusher"}) do local i=e.get_inventory(defines.inventory.crafter_input) rcon.print(e.get_recipe().name.." speed "..e.crafting_speed.." prod "..e.productivity_bonus.." made "..e.products_finished.." in "..serpent.line(i.get_contents())) end
local bl={} for _,e in pairs(s.find_entities_filtered{type="transport-belt",area={{-22,-10},{-13,11}}}) do for _,l in pairs(e.get_transport_line(1).get_contents()) do bl[l.name]=(bl[l.name] or 0)+l.count end for _,l in pairs(e.get_transport_line(2).get_contents()) do bl[l.name]=(bl[l.name] or 0)+l.count end end rcon.print("on west belts "..serpent.line(bl))
for _,e in pairs(s.find_entities_filtered{name={"thruster"}}) do local c=e.get_fluid_contents() rcon.print("thruster "..serpent.line(c)) break end
rcon.print("v "..math.floor(p.speed*60).." d "..p.distance.." damaged "..#p.damaged_tiles)'''
TEND = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../start/tend.lua')).read()
COOLANT = r'''for _,p in pairs(game.forces.player.platforms) do if p.name=='ship' then local n=0 for _,e in pairs(p.surface.find_entities_filtered{name='fusion-reactor'}) do n=n+e.insert_fluid{name='fluoroketone-cold',amount=1000} end rcon.print('coolant '..n) end end'''
MW = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end if not (p and p.hub) then return end local n=0 local lo=1 local b
for _,e in pairs(p.surface.find_entities_filtered{name="substation"}) do b=b or e end for k,v in pairs(b.electric_network_statistics.output_counts) do n=n+v end
for _,e in pairs(p.surface.find_entities_filtered{type={"beacon","assembling-machine"}}) do if e.electric_buffer_size>0 then lo=math.min(lo,e.energy/e.electric_buffer_size) end end rcon.print(string.format("%.0f %.3f",n,lo))'''
HURT = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end if not (p and p.hub) then return end local s=p.surface local o={} local dy=p.hub.position.y
for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do o[#o+1]=(e.type=="tile-ghost" and "floor" or e.ghost_name).."@"..math.floor(e.position.x)..","..math.floor(e.position.y-dy) end rcon.print("lost: "..table.concat(o," ",1,math.min(#o,40)))
local low=0 local m for _,e in pairs(s.find_entities_filtered{force="player"}) do if e.max_health>0 and e.health<e.max_health then low=low+1 end end local g=s.find_entities_filtered{name="railgun-turret"} local ge=1 for _,e in pairs(g) do ge=math.min(ge,e.energy/e.electric_buffer_size) end rcon.print("hurt "..low.." railguns "..#g.." least charge "..string.format("%.2f",ge))'''
def fly(bench, string, at, limit, step, count, stat=0, hurt=1, know=KNOW):
    log = open(f"/tmp/run.{bench}", "w", buffering=1)                                  # lines as they come; the caller prints them again at the end
    class Out(list):
        def append(s, x): list.append(s, x); log.write(x + "\n")
    out = Out(); out.append(f"== {bench} from {at} limit {limit}: " + launch(bench, string, STOCK, know, 0)); out.append(lua(bench, START % (json.dumps(SPARE), limit, "27,-14", "5e6" if os.environ.get("TOP") else "0"), "st"))
    for i in range(6): topup(bench, STOCK); go(bench, "10s"); lua(bench, COOLANT, "cool")                  # loading in orbit: belts, guns and tanks fill before it leaves
    topup(bench, STOCK); depart(bench, at); old = look(bench)[0]; pw = float((lua(bench, MW, "mw").split() or [0])[0])
    for i in range(count):
        if os.environ.get("TOP"): topup(bench, STOCK)                              # ammunition and power lent: only the hull is on trial
        if os.environ.get("MEND"):
            m = int(os.environ["MEND"]); said = []
            for j in range(step // m): go(bench, f"{m}s"); said.append(mend(bench, string).replace("ghosts ", ""))
            out.append("mended " + ", ".join(said))
        else:
            for j in range(max(1, step // 25)): go(bench, f"{step // max(1, step // 25)}s"); lua(bench, TEND, "tend"); a = lua(bench, HURT, "hurt").replace("electric-energy-interface@27,-14", "").split("\n"); (out.append(f"  +{(j + 1) * 25}s {a[0]} | {a[-1]}") if len(a[0]) > 8 else None)
        L = look(bench)
        if not L: out.append("no ship"); break
        r = L[0]
        if "d" not in r: out.append("off the leg: " + str({k: r.get(k) for k in ("at", "v", "lost")})); break
        if r.get("lost"): out.append(f"{(i + 1) * step}s LOST"); break
        H = r["hold"]; f = lambda d, k: d.get(k, 0) if isinstance(d, dict) else 0
        U = lambda k: (f(r["used"], k) - (f(old["used"], k) if old else 0)) / step; M = lambda k: (f(r["made"], k) - (f(old["made"], k) if old else 0)) / step
        line = (f"{(i + 1) * step}s d {r['d']:.4f} v {r['v']:.0f} hub {r['hub']:.0f} tiles {r['tiles']} ghosts {sum(r['ghost'].values()) if r['ghost'] else 0} dry {r['dry'] or 0} free {r['free']} | " + " ".join(f"{a}:{f(H, k)}(+{M(k):.1f}-{U(k):.1f})" for a, k in (("rnd", "railgun-ammo"), ("rkt", "explosive-rocket"), ("mag", "firearm-magazine"), ("Fe", "iron-ore"), ("Cu", "copper-ore"), ("C", "carbon"), ("S", "sulfur"), ("ice", "ice"), ("ca", "calcite"), ("exp", "explosives"), ("coal", "coal"), ("plate", "iron-plate"), ("st", "steel-plate"), ("cab", "copper-cable"), ("WALL", "stone-wall"), ("FLOOR", "space-platform-foundation"), ("RAIL", "railgun-turret"), ("REP", "repair-pack"))))
        q = lua(bench, MW, "mw").split(); q = [float(x) for x in q] if len(q) == 2 else [0, 0]; out.append(line.replace(" d ", f" {(q[0] - pw) / step / 1e6:.0f} MW, sat {q[1]:.2f} d ", 1)); pw = q[0]
        if hurt: out.append(lua(bench, HURT, 'hurt'))
        if r["v"] < 5: out.append("STANDS STILL"); break
        old = r
        if stat and (i + 1) % stat == 0: out.append(lua(bench, STAT, "stat"))
    return "\n".join(out)
def many(jobs, step, count, stat=0):
    """jobs: (start, limit, blueprint string); four at a time, a bench each"""
    import queue; free = queue.Queue(); [free.put(b) for b in os.environ.get("RIGS", "rig,rig2,rig3,rig4").split(",")]
    def one(j):
        b = free.get()
        try: return fly(b, j[2], j[0], j[1], step, count, stat)
        finally: free.put(b)
    with TP(4) as ex:
        for o in ex.map(one, jobs): print(o, flush=True)
if __name__ == "__main__":
    ats = [float(a) for a in sys.argv[1].split(",")]; lim = [int(a) for a in (sys.argv[4].split(",") if len(sys.argv) > 4 else ["1000"])]; sts = [open(f).read().strip() for f in os.environ["SHIPS"].split(",")] if os.environ.get("SHIPS") else [S.ship().string()]
    many([(a, lim[i % len(lim)], sts[i % len(sts)]) for i, a in enumerate(ats)], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[5]) if len(sys.argv) > 5 else 0)
