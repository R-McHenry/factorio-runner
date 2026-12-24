# after b49: ghosts of the wide wings off, spare floor outside the slim plan taken up again for the last holes
import sys; from ship import *
g=Game(ROOT+'/.game/main'); o=Orbit(g,'Magpie'); W=ship((9,-12)); F=o.floor(); out=F-W.floor; print(g.clock(),len(W.floor-F),'to do;',len(out),'outside',sorted(out))
P=';'.join(f'{x},{y}' for x,y in W.floor)
print(o.lua(f"local w={{}} for q in ('{P};'):gmatch('([^;]+);') do w[q]=true end local n=0 for _,e in pairs(s.find_entities_filtered{{type='tile-ghost'}}) do if not w[math.floor(e.position.x)..','..math.floor(e.position.y)] then e.destroy() n=n+1 end end rcon.print(n..' ghosts off')"))
# only tiles at the rim: farthest from the hub first
occ={c for e in W.ents for c in W.tiles(e['n'],*e['t'],e['d'])}
T=sorted(out,key=lambda c:-max(abs(c[0]),abs(c[1])))[:len(W.floor-F)+2]
print(o.lua("for _,p in pairs{"+','.join(f'{{{x},{y}}}' for x,y in T)+"} do local t=s.get_tile(p) t.order_deconstruction(f) end rcon.print('asked')"))
o.tiles(W); o.build(W)
for _ in range(12):
    g.run(10); o.wire(W); print(g.clock(),len(W.floor-o.floor()),len(o.floor()-W.floor),g.ghosts(o.surf),o.hold())
