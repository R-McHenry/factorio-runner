"""Laser turrets by fours round a pole, chained to a pole that has power."""
from bench import *
def group(g,x,y,k,start=None,skip=()):
    """k groups on free ground nearest x,y, each within wire of the last; returns [(pole, [turret centres])], bare poles have no turrets"""
    R=34; a=g.js(f"local t={{}} for i={int(x)-R},{int(x)+R} do local o='' for j={int(y)-R},{int(y)+R} do local ok=s.can_place_entity{{name='small-electric-pole',position={{i+0.5,j+0.5}},force=f,build_check_type=defines.build_check_type.manual}} o=o..(ok and '1' or '0') end t[#t+1]=o end rcon.print(helpers.table_to_json(t))")
    F={(int(x)-R+i,int(y)-R+j) for i,o in enumerate(a) for j,c in enumerate(o) if c=='1'}-set(skip)
    P=[tuple(map(float,l.split())) for l in g.lua(f"for _,e in pairs(s.find_entities_filtered{{type='electric-pole',force=f,area={{{{{x-R},{y-R}}},{{{x+R},{y+R}}}}}}}) do rcon.print(e.position.x-0.5 ..' '..e.position.y-0.5) end").split('\n') if l.strip()]
    if start: P=[start]
    def mod(c): return [(c[0]+i,c[1]+j) for i in range(-2,3) for j in range(-2,3) if i and j]
    far=lambda p,q:((p[0]-q[0])**2+(p[1]-q[1])**2)**.5
    ok=[c for c in F if all(t in F for t in mod(c))]; out=[]; left=k; T=set(); d0=lambda c:far(c,(x,y))
    while left:
        near=[c for c in ok if not (set(mod(c))|{c})&T and any(far(c,p)<=7.4 for p in P)]
        best=min(near,key=d0,default=None); m=min(map(d0,P)); hop=min((c for c in F if c not in T and any(far(c,p)<=7.4 for p in P) and d0(c)<m-2.5),key=d0,default=None)
        if best is not None and (hop is None or d0(best)<9 or d0(best)<=d0(hop)+1): out.append((best,[(best[0]+i,best[1]+j) for i in(-1,2) for j in(-1,2)])); T|=set(mod(best))|{best}; P.append(best); left-=1
        elif hop is not None: out.append((hop,[])); T.add(hop); P.append(hop)
        else: g.say('no ground for lasers near',x,y); break
        if len(out)>k+40: break
    return out
def order(g,L):
    for p,t in L:
        g.lua(f"if not s.find_entity('small-electric-pole',{{{p[0]+.5},{p[1]+.5}}}) then s.create_entity{{name='entity-ghost',inner_name='small-electric-pole',position={{{p[0]+.5},{p[1]+.5}}},force=f}} end")
        for x,y in t: g.lua(f"if not s.find_entity('laser-turret',{{{x},{y}}}) then s.create_entity{{name='entity-ghost',inner_name='laser-turret',position={{{x},{y}}},force=f}} end")
def alive(g,L): return int(g.lua("local n=0 for _,p in pairs{"+','.join(f'{{{x},{y}}}' for _,t in L for x,y in t)+"} do local e=s.find_entity('laser-turret',p) if e then n=n+1 end end rcon.print(n)"))
def ghosts_off(g,L): g.lua("for _,p in pairs{"+','.join(f'{{{x},{y}}}' for _,t in L for x,y in t)+"} do for _,e in pairs(s.find_entities_filtered{position=p,ghost_name='laser-turret'}) do e.destroy() end end")
def take(g,L):
    for p,t in L:
        for x,y in t: g.lua(f"local e=s.find_entity('laser-turret',{{{x},{y}}}) if e then e.order_deconstruction(f) end")
