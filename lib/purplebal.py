"""The purple works' cells (block (2,1), x 336-425, y 30-92) counted from the recipe for about 110 packs a minute, and each output hand held to a stock limit, so that no part eats what the others need.  purplebal.py"""
from cluster import *; from g import *; import mall
g=main()
WANT={'electric-furnace':(11,150),'productivity-module':(11,150),'rail':(9,3000)}
REQ={'electric-furnace':{'steel-plate':40,'advanced-circuit':20,'stone-brick':40},'productivity-module':{'advanced-circuit':20,'electronic-circuit':20},'rail':{'stone':150,'steel-plate':150,'iron-stick':150}}
A="area={{336,30},{425,92}}"
cells=lambda: [(int(a),int(b),r) for a,b,r in (l.split() for l in g.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='assembling-machine',%s}) do local r=e.get_recipe() if r then rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)..' '..r.name) end end"%A).split('\n') if l.strip())]
C=cells(); have={k:[c for c in C if c[2]==k] for k in WANT}; print({k:len(v) for k,v in have.items()})
spare=[c for k in WANT for c in have[k][WANT[k][0]:]]
for k,(n,_) in WANT.items():
    for _ in range(n-len(have[k])):
        if not spare: break
        x,y,o=spare.pop(); recipe(g,x,y,k); mall.request(g,(x-3,y),REQ[k]); print(x,y,o,'->',k)
LIM={k:v[1] for k,v in WANT.items()}; LIM.update({'stone-wall':200,'grenade':200,'speed-module':100,'iron-stick':1000,'pipe':1000,'iron-gear-wheel':4000,'engine-unit':1500,'firearm-magazine':1500,'laser-turret':60})
for k,n in LIM.items():
    print(k,g.lua("""local s=game.surfaces.nauvis local n=0 for _,e in pairs(s.find_entities_filtered{type='assembling-machine',%s}) do local r=e.get_recipe() if r and r.name=='%s' then
 local h=s.find_entities_filtered{type='inserter',position={e.position.x+2,e.position.y}}[1] if h then local c=h.get_or_create_control_behavior() c.connect_to_logistic_network=true c.logistic_condition={first_signal={type='item',name='%s'},comparator='<',constant=%d} n=n+1 end end end rcon.print(n)"""%(A,k,k,n)).strip(),end='; ')
# the rail cells' buffers: robots come late, so each keeps enough for a hundred and fifty rounds
for x,y,r in cells():
    if r=='rail': mall.request(g,(x-3,y),REQ['rail'])
