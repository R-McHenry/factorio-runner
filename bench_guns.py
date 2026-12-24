"""BENCH, free, in .game/look: N by N gun turrets with piercing rounds at a place, against the demolisher that comes. ARGS: X Y columns rows step seconds ammo [technologies]"""
import sys; sys.path.insert(0, '.')
from fk.planner.game import attach
g = attach('.game/look'); T = lambda: g.tick if not callable(g.tick) else g.tick()
BX, BY, nx, ny, st, SEC = (int(a) for a in sys.argv[1:7]); AMMO = sys.argv[7]; TECH = ''.join(f"'{t}'," for t in sys.argv[8:])
print(g.lua(f"""local s,f=game.surfaces.vulcanus,game.forces.player for _,n in ipairs{{{TECH}}} do f.technologies[n].researched=true end
local bx,by={BX},{BY} local u=nil for _,t in pairs(f.technologies) do if t.name:find('physical%-proj') or t.name:find('weapon%-shoot') then t.researched=false end end for _,n in ipairs{{{TECH}}} do f.technologies[n].researched=true end for _,e in pairs(s.find_entities_filtered{{area={{{{bx-50,by-50}},{{bx+50,by+50}}}},force='player'}}) do e.destroy() end
local n=0 for i=0,{nx}-1 do for j=0,{ny}-1 do local p={{bx+({st})*(i-({nx}-1)/2),by+({st})*(j-({ny}-1)/2)}} if s.can_place_entity{{name='gun-turret',position=p,force=f}} then local t=s.create_entity{{name='gun-turret',position=p,force=f}} t.insert{{name='{AMMO}',count=25}} n=n+1 end end end
local p={{x=bx,y=by}} rcon.print('guns '..n..' bait '..p.x..','..p.y)"""))
Q = f"local s=game.surfaces.vulcanus local o={{}} for _,v in pairs(s.get_segmented_units()) do local h=v.get_body_nodes()[1] if h and (h.x-({BX}))^2+(h.y-({BY}))^2<90000 then o[#o+1]=v.unit_number..':'..math.floor(v.health)..'@'..math.floor(h.x)..','..math.floor(h.y) end end rcon.print('guns '..s.count_entities_filtered{{name='gun-turret'}}..' '..table.concat(o,' '))"
last, low = None, {}
for i in range(SEC * 4):
    g.run_to(T() + 15); r = g.lua(Q).strip(); k = r.split()[1]
    for w in r.split()[2:]:
        u, h = w.split(':'); h = int(h.split('@')[0])
        if h < low.get(u, 30001) - 2000 or (h == 30000 and u not in low): low[u] = h; print(f"{i/4:.2f} s", r, flush=True)
    if k != last: print(f"{i/4:.2f} s", r, flush=True)
    last = k
print('end', r, 'lowest', low)
