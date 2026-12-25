"""bench (free): the ship flies Nauvis - Fulgora and back; what it makes, what it loses. v1.py GAME [magazines] [damage techs]"""
import sys; sys.path.insert(0,'challenge/lib')
from ship import *
g=Game(sys.argv[1]); g.studies=False; know=sys.argv[4:] 
g.lua("F.research_all_technologies() for _,p in pairs(F.platforms) do p.destroy(0) end"); g.run(1)
g.lua("for _,t in pairs(F.technologies) do if (t.name:find('physical') or t.name:find('weapon%-speed') or t.name:find('stronger')) then t.researched=false end end "+" ".join(f"F.technologies['{k}'].researched=true" for k in know))
sf=g.lua("local p=F.create_space_platform{name='Ship',planet='nauvis',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() rcon.print(p.surface.name)")
b=ship(); n={}
for e in b.ents: n[e["name"]]=n.get(e["name"],0)+1
n["space-platform-foundation"]=230
g.lua("for _,p in pairs(F.platforms) do "+" ".join(f"p.hub.insert{{name='{k}',count={v}}}" for k,v in n.items())+" p.paused=false end"); print(n)
print('floor',lay(g,sf,*FLOOR),noghosts(g,sf)); print(paste_on(g,sf,b), "ghosts", g.lua(f"rcon.print(game.surfaces['{sf}'].count_entities_filtered{{type={{'entity-ghost','tile-ghost'}}}})"))
g.lua(f"for _,p in pairs(F.platforms) do p.hub.insert{{name='firearm-magazine',count={sys.argv[2] if len(sys.argv)>2 else 400}}} p.paused=false end"); tap(g,sf,b,{"firearm-magazine":(400,100)}); print(noghosts(g,sf,300)); print("ghosts after building", g.lua(f"for _,e in pairs(game.surfaces['{sf}'].find_entities_filtered{{type={{'entity-ghost','tile-ghost'}}}}) do rcon.print(e.ghost_name..e.position.x..','..e.position.y) end"))
def look(full=False):
    r=g.lua("local s=game.surfaces['"+sf+"'] if not s then rcon.print('GONE') return end local p=s.platform local o='' for _,c in pairs(p.hub.get_inventory(1).get_contents()) do o=o..c.name..'='..c.count..' ' end local t=s.find_entities_filtered{name='storage-tank'}[1] local th=s.find_entities_filtered{name='thruster'}[1] rcon.print((p.space_location and p.space_location.name or string.format('%.2f',p.distance or 0))..' v='..string.format('%.0f',p.speed*60)..' w='..math.floor(p.weight)..' tiles '..s.count_tiles_filtered{name='space-platform-foundation'}..' ents '..#s.find_entities_filtered{force=F}..' hub '..math.floor(p.hub.health)..' | '..o..'| tank '..(t and serpent.line(t.get_fluid_contents()) or 'none')..' thr '..(th and serpent.line(th.get_fluid_contents()) or 'none')) "
      +("local st={} for k,v in pairs(defines.entity_status) do st[v]=k end for _,e in pairs(s.find_entities_filtered{force=F}) do if e.type~='electric-pole' and e.type~='solar-panel' and e.type~='decider-combinator' and e.type~='pipe' then local r='' pcall(function() r=e.get_recipe().name end) rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..tostring(st[e.status])..' '..r) end end" if full else ""))
    return r
if __name__=="__main__":
    for i in range(6): g.run(60)
    print(g.clock(), look(True)); route(g,"Ship",[("fulgora",[SECS(60)]),("nauvis",[SECS(60)])])
    N=int(sys.argv[3])
    for i in range(N): g.run(60); r=look(i==N-1); i%4==3 and print(g.clock(), r, flush=True)
