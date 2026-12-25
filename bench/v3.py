"""bench (free): one way Nauvis - Fulgora for a list of settings SPEED,AMMO,COUNT,TECHLEVEL (level n: damage and shooting speed 1..n). v3.py GAME setting..."""
import sys; sys.path[:0]=['challenge/lib','challenge/bench']
from ship import *
g=Game(sys.argv[1]); g.studies=False
g.lua("F.research_all_technologies()")
def trial(speed, ammo, count, level, panels=6, to="fulgora", minutes=40, make=ship, spares=None, **kw):
    g.lua("for _,p in pairs(F.platforms) do p.destroy(0) end"); g.run(1)
    g.lua("for _,t in pairs(F.technologies) do for _,k in pairs{'physical%-projectile','weapon%-shooting','stronger','laser%-weapons','laser%-shooting','refined'} do if t.name:find(k) then t.researched=false end end end "+" ".join(f"F.technologies['{k}-{n}'].researched=true" for n in range(1, level+1) for k in ("physical-projectile-damage", "weapon-shooting-speed")))
    sf=g.lua("local p=F.create_space_platform{name='Ship',planet='nauvis',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() p.paused=false rcon.print(p.surface.name)")
    b=make(panels, speed=speed, **kw); lay(g,sf,*FLOOR); g.lua("for _,p in pairs(F.platforms) do p.hub.insert{name='space-platform-foundation',count=400} end"); noghosts(g,sf); n={}
    for e in b.ents: n[e["name"]]=n.get(e["name"],0)+1
    g.lua("for _,p in pairs(F.platforms) do "+" ".join(f"p.hub.insert{{name='{k}',count={v}}}" for k,v in n.items())+" end"); paste_on(g,sf,b); ok=noghosts(g,sf); g.run(30); flush(g,sf); tap(g,sf,b,{})
    g.lua(f"for _,p in pairs(F.platforms) do p.hub.insert{{name='{ammo}',count={count}}} end"); g.run(500)
    if spares: g.lua("for _,p in pairs(F.platforms) do "+" ".join(f"p.hub.insert{{name='{k}',count={v}}}" for k,v in spares.items())+" end")
    n0=int(g.lua(f"rcon.print(#game.surfaces['{sf}'].find_entities_filtered{{force=F}})")); route(g,"Ship",[(to,[SECS(6000)])]); t=0; sp=[]
    while t<minutes*60:
        g.run(20); t+=20
        r=g.lua(f"local s=game.surfaces['{sf}'] if not s then rcon.print('GONE') return end local p=s.platform if not (p.hub and p.hub.valid) then rcon.print('GONE hub') return end local gt=s.find_entities_filtered{{name='gun-turret'}}[1] local l={{}} for _,e in pairs(s.find_entities_filtered{{type='entity-ghost'}}) do l[e.ghost_name]=(l[e.ghost_name] or 0)+1 end rcon.print((p.space_location and p.space_location.name or string.format('%.2f',p.distance or 0))..' speed '..string.format('%.0f',p.speed*60)..' ents '..#s.find_entities_filtered{{force=F}}..' ammo '..p.hub.get_inventory(1).get_item_count('{ammo}')..(gt and ' gun '..math.floor(gt.health)..' kills '..gt.kills or ' NO GUN')..' lost '..serpent.line(l))")
        sp += [int(re.search(r'speed (-?\d+)', r)[1])] if 'speed' in r else []
        if r.startswith("GONE") or r.startswith(to): break
        last=r
    print(f"speed {speed} {ammo} {count} level {level} built {ok} n0 {n0}: {t}s {kw} speeds {sp[::3]} -> {r}" + ("  before: "+last if r.startswith("GONE") else ""), flush=True); return r
SPARE = {'gun-turret': 8, 'inserter': 10, 'medium-electric-pole': 10, 'solar-panel': 6, 'decider-combinator': 10, 'constant-combinator': 3, 'asteroid-collector': 2, 'crusher': 2, 'pipe': 10, 'pipe-to-ground': 4, 'pump': 3, 'storage-tank': 1, 'space-platform-foundation': 60, 'chemical-plant': 1, 'thruster': 1}
if __name__=="__main__":
    for a in sys.argv[2:]:
        s=a.split(","); trial(int(s[0]), s[1], int(s[2]), int(s[3]))
