"""how many chunks do collectors catch at speed? three places a side: beside the body behind the bow (upper, lower), and turned aft"""
import math; from try6 import *
CNT = r'''local p for _,q in pairs(game.forces.player.platforms) do p=q end if not (p and p.hub) then rcon.print("LOST") return end local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local s=p.surface local o=""
for _,e in pairs(s.find_entities_filtered{name="asteroid-collector"}) do local i=e.get_output_inventory() local n={} local t=0 for _,c in pairs(i.get_contents()) do local k=c.name:sub(1,2) n[k]=(n[k] or 0)+c.count t=t+c.count end i.clear() o=o..string.format("(%.0f,%.0f %s) %d %s slots %d %s | ",e.position.x,e.position.y,e.quality.name:sub(1,1),t,serpent.line(n):gsub('[" ]',""),#i,N[e.status]) end
rcon.print(string.format("d %.3f v %.0f ",p.distance,p.speed*60)..o)'''
def one(job):
    b, at, fill = job; s = whole(f"c{at}", at, 11, "RG", 0, fill, raim=("medium", "small"), aim=["huge", "big"], mag="piercing-rounds-magazine")
    top = min(r[1] for r in s["rects"]); x0, x1 = -22, 21; aft = max(r[3] for r in s["rects"])
    spots = [(x0 - 1.5, top + 4.5, 12), (x0 - 1.5, top + 11.5, 12), (x0 - 1.5, top + 17.5, 12), (x1 + 2.5, top + 4.5, 4), (x1 + 2.5, top + 11.5, 4), (x1 + 2.5, top + 17.5, 4), (-16.5, 0.5, 12), (17 - .5, 0.5, 4), (x0 - 2.5, 14.5, 12), (x0 - 1.5, top + 1.5, 0), (x1 + 2.5, top + 1.5, 0)]
    for X, Y, d in spots:
        a, b_, c_, d_ = [int(math.floor(z)) for z in (X - 1, Y - 1, X + 1, Y + 1)]; s["rects"].append([a + (d == 12), b_ + (d == 0), c_ - (d == 4), d_]); s["ents"].append(["asteroid-collector", X, Y, d, "legendary", {}])
    for sx in (x0 + 1, x1): s["ents"].append(["substation", sx, top + 24, 0, "legendary", {}])
    k = know(8, 1, 13, 13, 14); fly(b, [s], k, 10, 10); o = [f"== at {at} fill {fill}"]; lua(b, CNT, "c")
    for i in range(3): fk("sim", "run", "10s", "--folder", f".game/{b}"); o.append(lua(b, CNT, "c").splitlines()[0])
    return "\n".join(o)
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one, [(b, float(x.split(":")[0]), float(x.split(":")[1])) for b, x in zip(("rig", "rig2", "rig3", "rig4"), sys.argv[1:])]): print(r)
