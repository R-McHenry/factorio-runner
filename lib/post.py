"""python challenge/lib/post.py X,Y,N ... : groups of N turrets near those places, magazines with them"""
from g import *; from cluster import *; import ammo, sys
def posts(g, P, mags=12):
    n=have(g,'piercing-rounds-magazine','firearm-magazine','gun-turret'); ammo.AMMO[0]='piercing-rounds-magazine' if n[0]>400 else 'firearm-magazine'
    S=stands(g); L=Layout()
    for x,y,k in P: L.merge(ammo.group(g,x,y,k,mags,S)); S=(S[0],S[1]|set(L.occ))
    return n,L.clash[:3],L.paste(g)
def auto(g, n=5, r=30):
    """as many groups as turrets are in stock, by the roboports furthest from any turret, the outer ones first"""
    import json, math
    t=json.loads(g.lua("local s=game.surfaces.nauvis local R,T={},{} for _,e in pairs(s.find_entities_filtered{name='roboport',force='player'}) do R[#R+1]={e.position.x,e.position.y} end for _,e in pairs(s.find_entities_filtered{name={'gun-turret','entity-ghost'},force='player'}) do if e.name=='gun-turret' or e.ghost_name=='gun-turret' then T[#T+1]={e.position.x,e.position.y} end end rcon.print(helpers.table_to_json{R=R,T=T})"))
    left=have(g,'gun-turret')[0]//n; T=t['T']; P=[]
    while left>len(P):
        near=lambda p: sum(math.dist(p,q)<r for q in T)
        c=[p for p in t['R'] if near(p)<n]
        if not c: break
        p=min(c,key=lambda p:(near(p),min(p[0]-137,617-p[0],p[1]+95,385-p[1])))
        out=[(p[0]+7*a,p[1]+7*b) for a in (-1,0,1) for b in (-1,0,1)]; q=max(out,key=lambda q:min([math.dist(q,z) for z in T] or [0]))
        P.append((int(q[0]),int(q[1]),n)); T+= [list(q)]*n
    return P and posts(g,P)
if __name__=='__main__': print(auto(main()) if sys.argv[1]=='auto' else posts(main(),[tuple(map(int,a.split(','))) for a in sys.argv[1:]]))
