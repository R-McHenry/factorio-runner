"""The space platform: everything goes through the hub (ring of hands round it): two collectors in front, three crushers, a furnace, two pack machines, six solar panels, a hand that throws surplus ore into space.
star.py draw | go | bench"""
from cluster import *; from g import *; import sys
def star():
    L=Layout(); q=lambda n:dict(name=n,quality='normal',comparator='=')
    for x,hx in ((-4,-3),(1,2)): L.at('asteroid-collector',x,-8,3,3,d=N); L.at('inserter',hx,-5,d=N)
    for y,r in ((-4,'metallic-asteroid-crushing'),(-1,'carbonic-asteroid-crushing'),(2,'oxide-asteroid-crushing')):
        L.at('crusher',5,y,2,3,recipe=r); L.at('inserter',4,y,d=W); L.at('inserter',4,y+1,d=E)
    L.at('electric-furnace',-8,-4,3,3); L.at('fast-inserter',-5,-4,d=E,use_filters=True,filters=[dict(index=1,**q('iron-ore'))]); L.at('inserter',-5,-3,d=W)
    L.at('assembling-machine-2',-8,0,3,3,recipe='space-science-pack'); L.at('inserter',-5,0,d=E); L.at('inserter',-5,1,d=W)
    L.at('assembling-machine-2',1,5,3,3,recipe='space-science-pack'); L.at('inserter',1,4,d=N); L.at('inserter',2,4,d=S)
    L.at('inserter',-5,3,d=E,use_filters=True,filters=[dict(index=1,**q('iron-ore'))])      # surplus ore goes overboard: it would fill the hub
    for x,y in ((-5,5),(-2,5),(-4,8),(0,8),(-2,11),(1,11)): L.at('solar-panel',x,y,3,3)
    for p in ((0,-5),(4,-2),(4,1),(-1,4),(-5,-1),(-1,8)): L.at('medium-electric-pole',*p)
    return L
def tiles(L):          # a collector stands with its front row over open space
    T=set(L.occ)
    T|={(x,y) for x in range(-5,5) for y in range(-5,5)}
    return sorted(c for c in T if c[1]!=-8 or c[0] not in (-4,-3,-2,1,2,3))
def lay(g, surface, free=False):
    L=star(); T=tiles(L)
    print(L.bill(), 'tiles', len(T)-100, L.clash)
    t=','.join('{%d,%d}'%c for c in T)
    print(g.lua(f"local s=game.surfaces['{surface}'] local n=0 for _,c in pairs{{{t}}} do local p={{c[1]+.5,c[2]+.5}} if s.get_tile(c[1],c[2]).name~='space-platform-foundation' then "+("s.set_tiles({{name='space-platform-foundation',position=c}},true,false) n=n+1" if free else "if s.create_entity{name='tile-ghost',inner_name='space-platform-foundation',position=p,force='player'} then n=n+1 end")+" end end rcon.print('tiles '..n)"))
    print(L.paste(g,surface,free=free))
if __name__=='__main__':
    a=sys.argv[1]
    if a=='draw': L=star(); print(L.bill(),len(tiles(L))-100,L.clash)
    if a=='go': lay(main(),'platform-1')
    if a=='bench':
        from bench import lab
        g=lab(); print(g.lua("local f=game.forces.player f.research_all_technologies() local p=f.create_space_platform{name='T'..game.tick,planet='nauvis',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() rcon.print(p.surface.name)")); s=g.lua("local n for i,p in pairs(game.forces.player.platforms) do if p.index>=(m or 0) then m=p.index n=p.surface.name end end rcon.print(n)").strip(); lay(g,s,True)
