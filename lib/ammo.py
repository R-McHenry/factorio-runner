"""Standing turrets: groups laid as ghosts with their magazines, and topped up again by a pasted order for magazines."""
from cluster import *; from g import *; import json, math
AMMO=['firearm-magazine']
def order(n,m): return [dict(id=dict(name=n),items=dict(in_inventory=[dict(inventory=1,stack=0,count=m)]))]
def group(g, x, y, n=6, mags=20, S=None):
    P,C=S or stands(g); L=Layout(); k=0
    for c in sorted(((x+2*i,y+2*j) for i in range(-6,7) for j in range(-6,7)), key=lambda c: math.dist(c,(x,y))):
        if k==n: break
        if any((c[0]+i,c[1]+j) in C or (c[0]+i,c[1]+j) in L.occ for i in (0,1) for j in (0,1)): continue
        L.at('gun-turret',*c,2,2,items=order(AMMO[0],mags)); k+=1
    return L
def top(g, low=8, mags=20):
    """turrets under `low` magazines ask for more"""
    t=json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='gun-turret',force='player'}) do local n=e.get_inventory(defines.inventory.turret_ammo).get_item_count() if n<%d and not (e.item_request_proxy) then o[#o+1]={e.position.x,e.position.y,n} end end rcon.print(#o>0 and helpers.table_to_json(o) or '[]')"%low))
    if not t: return 'turrets full'
    L=Layout()
    for x,y,n in t: L.add('gun-turret',x,y,0,2,2,items=order(AMMO[0],mags-n))
    return f'{len(t)} turrets low: '+L.paste(g)
def state(g): return g.lua("local s=game.surfaces.nauvis local n,m,z=0,0,0 for _,e in pairs(s.find_entities_filtered{name='gun-turret',force='player'}) do n=n+1 local a=e.get_inventory(defines.inventory.turret_ammo).get_item_count() m=m+a if a==0 then z=z+1 end end rcon.print('turrets '..n..' mags '..m..' empty '..z..' foes near city '..s.count_entities_filtered{force='enemy',type='unit',area={{-150,-150},{440,260}}})").strip()
POSTS=[(70,-46),(68,40),(24,4),(22,-52),(118,-52),(250,-104),(330,-104),(436,-92),(436,-20),(436,40),(436,110),(436,157),(404,205),(300,205)]
if __name__=='__main__':
    import sys; g=main()
    if sys.argv[1]=='posts':
        S=stands(g); L=Layout()
        for x,y in POSTS: L.merge(group(g,x,y,5,20,S))
        print(L.clash,L.bill()); print(L.paste(g))
    if sys.argv[1]=='top': print(top(g))
    print(state(g))
