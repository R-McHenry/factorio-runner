"""BENCH: what stays broken, and what the hub holds to mend it with."""
import sys; from works import *
Q = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end if not (p and p.hub) then rcon.print("LOST") return end local s=p.surface local hy=p.hub.position.y local o={}
for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do local k=e.ghost_name local pr=e.type=="tile-ghost" and prototypes.tile[k] or prototypes.entity[k] local it=pr.items_to_place_this[1].name local q=e.quality and e.quality.name or "normal" o[#o+1]=k.."@"..math.floor(e.position.x)..","..math.floor(e.position.y-hy).." "..q.." has "..p.hub.get_inventory(1).get_item_count{name=it,quality=q} end
rcon.print(game.tick.." v "..math.floor(p.speed*60).." ghosts "..#o.." : "..table.concat(o," | ",1,math.min(12,#o)))'''
st = S.ship().string()
def one(j):
    b, at = j; launch(b, st, STOCK, KNOW, 0); lua(b, START % (json.dumps(SPARE), 250, "27,-14", "0"), "st")
    for i in range(6): topup(b, STOCK); go(b, "10s")
    topup(b, STOCK); depart(b, at); out = [f"== {at}"]
    for i in range(24):
        go(b, "10s"); t = lua(b, Q, "m"); out.append(t)
        if "LOST" in t: break
    return "\n".join(o for o in out if "ghosts 0" not in o)
with TP(4) as ex:
    for o in ex.map(one, zip(("rig", "rig2", "rig3", "rig4"), map(float, sys.argv[1:]))): print(o[:3500])
