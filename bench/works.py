"""BENCH: the whole ship on its own production. python works.py AT1,AT2 STEP COUNT [limit km/s ...]: a bench a start, all in parallel.
   Lent by script on the bench only: the first charge of the power net, the coolant and the fusion cells, the hub's first stock."""
import sys, os; sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "../ship")]
from fit import *; import ship as S
from concurrent.futures import ThreadPoolExecutor as TP
STOCK = {"iron-ore": 600, "copper-ore": 200, "carbon": 600, "sulfur": 600, "ice": 400, "calcite": 200, "railgun-ammo": 200, "explosive-rocket": 1200, "firearm-magazine": 800,
         "space-platform-foundation": 400, "repair-pack": 200}
SPARE = {"thruster": 10, "railgun-turret": 10, "rocket-turret": 10, "gun-turret": 20, "bulk-inserter": 20, "fast-inserter": 20, "stack-inserter": 20, "asteroid-collector": 3, "beacon": 3, "speed-module-3": 20}
START = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end local s=p.surface local h=p.hub
for k,v in pairs(helpers.json_to_table('%s')) do h.get_inventory(1).insert{name=k,count=v,quality="legendary"} end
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
local b=s.find_entities_filtered{type="beacon"}[1] local e=s.create_entity{name="electric-energy-interface",position={%s},force="player"} if e then e.power_production=0 e.power_usage=0 e.electric_buffer_size=3e9 e.energy=3e9 end'''
STAT = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end if not (p and p.hub) then rcon.print("LOST") return end local s=p.surface local n={} for k,v in pairs(defines.entity_status) do n[v]=k end
local o={} for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","fusion-generator","fusion-reactor","thruster","pump","asteroid-collector","beacon"}}) do local ok,r=pcall(function() return e.get_recipe() end) local k=e.name..(ok and r and (":"..r.name) or "").." "..(n[e.status] or e.status) o[k]=(o[k] or 0)+1 end
local t={} for k,v in pairs(o) do t[#t+1]=k.." x"..v end table.sort(t) rcon.print(table.concat(t,"\n"))
local q=s.find_entities_filtered{name="substation"}[1].electric_network_statistics for _,d in ipairs{"input","output"} do local l=0 local w={} for k,v in pairs(q[d.."_counts"]) do local f=q.get_flow_count{name=k,category=d,precision_index=defines.flow_precision_index.five_seconds} if f>1e4 then w[#w+1]=(type(k)=="table" and k.name or k).." "..math.floor(f*60/1e6+.5) end l=l+f end table.sort(w) rcon.print("MW "..d.." "..math.floor(l*60/1e6).." : "..table.concat(w,", ")) end
for _,e in pairs(s.find_entities_filtered{name={"thruster"}}) do local c=e.get_fluid_contents() rcon.print("thruster "..serpent.line(c)) break end
rcon.print("v "..math.floor(p.speed*60).." d "..p.distance.." damaged "..#p.damaged_tiles)'''
def fly(bench, string, at, limit, step, count, stat=0, know=KNOW):
    out = [f"== {bench} from {at} limit {limit}: " + launch(bench, string, STOCK, know, at)]; out.append(lua(bench, START % (json.dumps(SPARE), limit, "24,34"), "st")); old = None
    for i in range(count):
        go(bench, f"{step}s"); r = look(bench)[0]
        if r.get("lost"): out.append(f"{(i + 1) * step}s LOST"); break
        H = r["hold"]; f = lambda d, k: d.get(k, 0) if isinstance(d, dict) else 0
        U = lambda k: (f(r["used"], k) - (f(old["used"], k) if old else 0)) / step; M = lambda k: (f(r["made"], k) - (f(old["made"], k) if old else 0)) / step
        out.append(f"{(i + 1) * step}s d {r['d']:.4f} v {r['v']:.0f} hub {r['hub']:.0f} tiles {r['tiles']} ghosts {sum(r['ghost'].values()) if r['ghost'] else 0} dry {r['dry'] or 0} free {r['free']} | " + " ".join(f"{a}:{f(H, k)}(+{M(k):.1f}-{U(k):.1f})" for a, k in (("rnd", "railgun-ammo"), ("rkt", "explosive-rocket"), ("mag", "firearm-magazine"), ("Fe", "iron-ore"), ("Cu", "copper-ore"), ("C", "carbon"), ("S", "sulfur"), ("ice", "ice"), ("ca", "calcite"), ("exp", "explosives"), ("coal", "coal"), ("plate", "iron-plate"), ("st", "steel-plate"), ("cab", "copper-cable"), ("rk0", "rocket"))))
        old = r
        if stat and (i + 1) % stat == 0: out.append(lua(bench, STAT, "stat"))
    return "\n".join(out)
if __name__ == "__main__":
    ats = [float(a) for a in sys.argv[1].split(",")]; step, count = int(sys.argv[2]), int(sys.argv[3]); lim = [int(a) for a in (sys.argv[4].split(",") if len(sys.argv) > 4 else ["1000"])]; stat = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    st = S.ship().string()
    with TP(4) as ex:
        for o in ex.map(lambda q: fly(q[0], st, q[1], lim[ats.index(q[1]) % len(lim)], step, count, stat), zip(("rig", "rig2", "rig3", "rig4"), ats)): print(o, flush=True)
