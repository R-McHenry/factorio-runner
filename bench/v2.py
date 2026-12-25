"""bench (free): the ship at a set speed, there and back. v2.py GAME SPEED MAGAZINES FLOOR MINUTES [techs]"""
import sys; sys.path[:0]=['challenge/lib','challenge/bench']
argv=sys.argv; sys.argv=['v1',argv[1],argv[3],'0']; 
from ship import *
g=Game(argv[1]); g.studies=False; techs=argv[6:]
src=open('challenge/bench/v1.py').read(); 
g.lua("F.research_all_technologies() for _,p in pairs(F.platforms) do p.destroy(0) end"); g.run(1)
g.lua("for _,t in pairs(F.technologies) do if (t.name:find('physical') or t.name:find('weapon%-speed') or t.name:find('stronger') or t.name:find('laser')) then t.researched=false end end "+" ".join(f"F.technologies['{k}'].researched=true" for k in techs))
sf=g.lua("local p=F.create_space_platform{name='Ship',planet='nauvis',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() p.paused=false rcon.print(p.surface.name)")
exec(src[src.index('def look'):src.index('if __name__')])
b=ship(speed=int(argv[2])); g.lua(f"for _,p in pairs(F.platforms) do p.hub.insert{{name='space-platform-foundation',count=230+{argv[4]}}} end"); lay(g,sf,*FLOOR); noghosts(g,sf)
n={}
for e in b.ents: n[e["name"]]=n.get(e["name"],0)+1
g.lua("for _,p in pairs(F.platforms) do "+" ".join(f"p.hub.insert{{name='{k}',count={v}}}" for k,v in n.items())+" end"); print(paste_on(g,sf,b)); noghosts(g,sf); g.run(30); flush(g,sf); tap(g,sf,b,{"firearm-magazine":(int(argv[3]),100)})
g.lua(f"for _,p in pairs(F.platforms) do p.hub.insert{{name='firearm-magazine',count={argv[3]}}} for _,k in pairs{{'inserter','crusher','asteroid-collector','gun-turret','solar-panel','medium-electric-pole','decider-combinator','pump','pipe'}} do p.hub.insert{{name=k,count=2}} end end")
g.run(500); print(look()); route(g,"Ship",[("fulgora",[SECS(60)]),("nauvis",[SECS(6000)])])
n=0
while n<int(argv[5]):
    g.run(120); n+=2; r=look()
    if n%10==0 or r=='GONE': print(n,r[:330],flush=True)
    if r=='GONE' or (r.startswith('nauvis') and n>12): print(n,r[:330]); break
