"""one ship a second at a time: hub, and big and huge ones that got past the bow; the last lines before it is lost. words: BENCH AT SPEC SECS"""
from try6 import *
LUA = r'''local p for _,q in pairs(game.forces.player.platforms) do p=q end if not (p and p.surface and p.hub) then rcon.print("LOST") return end local s=p.surface
local z={} for _,e in pairs(s.find_entities_filtered{type="asteroid",area={{-26,TOP},{26,30}}}) do local k=e.name:sub(1,1) if k=="b" or k=="h" or k=="m" and math.abs(e.position.x)<8 then z[#z+1]=string.format("%s%s%.0f,%.0f h%.0f",k,e.name:match("prom") and "p" or "",e.position.x,e.position.y,e.health) end end
local t={} for _,e in pairs(s.find_entities_filtered{type="tile-ghost"}) do local y=math.floor(e.position.y/4)*4 local x=math.floor(e.position.x/8)*8 t[x..","..y]=(t[x..","..y] or 0)+1 end
local g={} for _,e in pairs(s.find_entities_filtered{type="entity-ghost"}) do g[e.ghost_name]=(g[e.ghost_name] or 0)+1 end
rcon.print(string.format("t %d hub %d v %.0f ",game.tick,p.hub.health,p.speed*60).." NEAR "..table.concat(z," ").." GHOST "..serpent.line(g):gsub('"',"").." FLOOR "..serpent.line(t):gsub('"',""))'''
b, at, spec, secs = sys.argv[1], float(sys.argv[2]), sys.argv[3], int(sys.argv[4]); n, rows, side, fill = spec.split(":")
sh = whole(spec, at, int(n), rows, int(side), float(fill)); top = min(r[1] for r in sh["rects"]); k = know(8, 1, 13, 13, 13); fly(b, [sh], k, 8, 8)
last = []
for i in range(secs):
    fk("sim", "run", "1s", "--folder", f".game/{b}"); r = lua(b, LUA.replace("TOP", str(top)), "w").splitlines()[0]; last.append(r[:700])
    if r == "LOST": break
print("==", spec, "after", 8 + len(last), "s"); print("\n".join(last[-7:]))
