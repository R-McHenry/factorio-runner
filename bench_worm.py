"""BENCH, free, in .game/look: N gun turrets beside the tungsten field's demolisher, a pole on its ground as bait. ARGS: ammo, columns, rows"""
import sys; sys.path.insert(0, '.')
from fk.planner.game import attach
TECH = ''.join(f",'{t}'" for t in sys.argv[9:])
g = attach('.game/look'); T = lambda: g.tick if not callable(g.tick) else g.tick()
ammo, nx, ny = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
X, Y, BX, BY, U = (int(a) for a in sys.argv[4:9])        # the guns' corner, the bait, the demolisher's number
g.lua("for _,p in pairs(game.forces.player.platforms) do p.destroy(1) end")
print(g.lua(f"""local s,f=game.surfaces.vulcanus,game.forces.player for _,n in ipairs{{'physical-projectile-damage-1','physical-projectile-damage-2','weapon-shooting-speed-1','weapon-shooting-speed-2'{TECH}}} do f.technologies[n].researched=true end
for _,e in pairs(s.find_entities_filtered{{area={{{{{min(X,BX)-6},{min(Y,BY)-6}}},{{{max(X+2*nx,BX)+6},{max(Y+2*ny,BY)+6}}}}},type={{'simple-entity','cliff','ammo-turret','electric-pole'}}}}) do e.destroy() end
local n=0 for i=0,{nx}-1 do for j=0,{ny}-1 do local p={{{X}+2*i,{Y}+2*j}} if s.can_place_entity{{name='gun-turret',position=p,force=f}} then local t=s.create_entity{{name='gun-turret',position=p,force=f}} t.insert{{name='{ammo}',count=10}} n=n+1 end end end
for _,p in pairs{{{{{BX},{BY}}},{{{BX}+3,{BY}+1}},{{{BX}-3,{BY}}}}} do local t=s.get_territory_for_chunk{{math.floor(p[1]/32),math.floor(p[2]/32)}} local e=s.create_entity{{name='medium-electric-pole',position=p,force=f}} rcon.print(tostring(e and e.valid)..' territory '..tostring(t~=nil)) end rcon.print('turrets '..n)"""))
Q = f"local s=game.surfaces.vulcanus local u for _,v in pairs(s.get_segmented_units()) do if v.unit_number=={U} then u=v end end local h=u and u.segments[1] rcon.print('guns '..s.count_entities_filtered{{name='gun-turret',area={{{{{X}-3,{Y}-3}},{{{X}+60,{Y}+60}}}}}}..' demolisher '..(u and (math.floor(u.health)..' at '..math.floor(h.position.x)..','..math.floor(h.position.y)..' ai '..u.get_ai_state().type) or 'gone'))"
last = None
for i in range(40):
    g.run_to(T() + 180); r = g.lua(Q).strip()
    if r.split(' at ')[0] != last or i % 20 == 0: print(3 * (i + 1), 's', r, flush=True)
    last = r.split(' at ')[0]
    if 'gone' in r: break
