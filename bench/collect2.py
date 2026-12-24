"""chunks a second by kind when a collector takes one kind only. Outboard at the aft end of the bow (y -9..), five a side"""
import math; from try6 import *
CNT = r'''local p for _,q in pairs(game.forces.player.platforms) do p=q end if not (p and p.hub) then rcon.print("LOST") return end local s=p.surface local o=""
for _,e in pairs(s.find_entities_filtered{name="asteroid-collector"}) do local i=e.get_output_inventory() o=o..string.format("%s@%.0f,%.0f=%d ",(e.get_filter(1).name or e.get_filter(1)):sub(1,2),e.position.x,e.position.y,i.get_item_count()) i.clear() end
rcon.print(string.format("d %.3f v %.0f ",p.distance,p.speed*60)..o)'''
def one(job):
    b, at, fill = job; s = whole(f"c{at}", at, 11, "RG", 0, fill, bodyw=44, bodyh=20, raim=("medium", "small"), aim=["huge", "big"], mag="piercing-rounds-magazine")
    top = max(r[1] for r in s["rects"] if r[2] - r[0] == 43 and r[3] - r[1] >= 18); kinds = ["carbonic", "metallic", "oxide", "carbonic", "carbonic"]
    for i, k_ in enumerate(kinds):
        for sx, d in ((-1, 12), (1, 4)):
            X = -22 - 1.5 if sx < 0 else 22 + 1.5; y = top + 1 + 4 * i
            s["rects"].append([-24, y, -23, y + 2] if sx < 0 else [22, y, 23, y + 2]); s["ents"].append(["asteroid-collector", X, y + 1.5, d, "legendary", {"chunk": k_ + "-asteroid-chunk"}])
    for X in (-20, 21): s["ents"].append(["substation", X, top + 8, 0, "legendary", {}])
    k = know(8, 1, 13, 13, 14); fly(b, [s], k, 10, 10); o = [f"== at {at} fill {fill}"]; lua(b, CNT, "c")
    for i in range(3): fk("sim", "run", "5s", "--folder", f".game/{b}"); o.append(lua(b, CNT, "c").splitlines()[0])
    return "\n".join(o)
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, [(b, float(x.split(":")[0]), float(x.split(":")[1])) for b, x in zip(("rig", "rig2", "rig3", "rig4"), sys.argv[1:])]): print(r)
