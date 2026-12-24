"""one ship, a line every few seconds: what is close, and what goes first"""
from try1 import *
LUA = r'''local p for _,q in pairs(game.forces.player.platforms) do p=q end if not (p and p.surface and p.hub) then rcon.print("LOST") return end local s=p.surface
local st=game.forces.player.get_item_production_statistics(s) local z={} for _,e in pairs(s.find_entities_filtered{type="asteroid",area={{-24,-75},{24,-22}}}) do local b=math.floor((-e.position.y-22)/13) local k=e.name:sub(1,1) z[k]=z[k] or {0,0,0,0,0} z[k][b+1]=z[k][b+1]+1 end
local g={} for _,e in pairs(s.find_entities_filtered{type="entity-ghost"}) do g[e.ghost_name]=(g[e.ghost_name] or 0)+1 end
local hurt,am,nr=0,0,0 for _,e in pairs(s.find_entities_filtered{name="railgun-turret"}) do nr=nr+1 hurt=hurt+(e.health/e.max_health) if e.energy<1e7 then am=am+1 end end
rcon.print(string.format("d %.4f v %.0f rounds %d rail %d health %.2f weak %d tiles %d ",p.distance,p.speed*60,st.get_output_count("railgun-ammo"),nr,hurt/math.max(1,nr),am,s.count_tiles_filtered{name="space-platform-foundation"})..serpent.line(z).." ghosts "..serpent.line(g))'''
def watch(bench, ship, know, secs, step):
    fly(bench, [ship], know, step, step); print("== ", ship["name"])
    for i in range(int(secs / step)):
        fk("sim", "run", f"{step}s", "--folder", f".game/{bench}"); r = lua(bench, LUA, "w").splitlines()[0]; print(r[:420])
        if r == "LOST": break
if __name__ == "__main__":
    know = {"railgun-damage-1": 1, "railgun-shooting-speed-1": int(sys.argv[3])}
    watch(sys.argv[4] if len(sys.argv) > 4 else "rig", flat("w40", float(sys.argv[1]), 40, int(sys.argv[2])), know, 40, 2)
