"""Forts on the fire line: a branch from a plain pipe of the line to six flamethrower turrets side by side, fourteen guns before and beside them, a port behind.
python challenge/seed/s44.py go X,Y,FACE ...   (the pipe nearest to X,Y that has room)"""
from cluster import *; from g import *; import sys, json, math
def fort(L,T,face,guns=14):
    """T: the pipe to branch from; local (u along the front, v outwards)"""
    x,y=T; m={S:lambda u,v:(x+u,y+v),E:lambda u,v:(x+v,y+u),W:lambda u,v:(x-v,y+u),N:lambda u,v:(x+u,y-v)}[face]
    def box(name,u,v,w,h,**k):
        c=[m(u+i,v+j) for i in range(w) for j in range(h)]; X=min(a for a,_ in c); Y=min(b for _,b in c); W_,H_=(w,h) if face in (S,N) else (h,w); L.at(name,X,Y,W_,H_,**k)
    for v in (1,2,3,4): box('pipe',0,v,1,1)
    for u in (1,3,5,-2,-4,-6): box('flamethrower-turret',u,4,2,3,d=face)
    am=[dict(id=dict(name='piercing-rounds-magazine'),items=dict(in_inventory=[dict(inventory=1,stack=0,count=10)]))]
    G=[(u,8) for u in (0,-2,2,-4,4,-6,6,-8)]+[(8,8),(8,5),(-9,5),(8,3),(-9,3),(10,6),(-11,6)]
    for u,v in G[:guns]: box('gun-turret',u,v,2,2,items=am)
def lay_(g,wants,ports=True):
    P,C=stands(g); L=Layout()
    pipes=json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name={'pipe','entity-ghost'},area={{100,-105},{640,420}}}) do if e.name=='pipe' or e.ghost_name=='pipe' then local x,y=math.floor(e.position.x),math.floor(e.position.y) if y==404 or y==-100 or x==118 or x==626 then o[#o+1]={x,y} end end end rcon.print(helpers.table_to_json(o))"))
    for wx,wy,f in wants:
        for T in sorted(pipes,key=lambda q:math.dist(q,(wx,wy))):
            t=Layout(); fort(t,T,f)
            if (T[1]!=404 if f==S else T[1]!=-100 if f==N else T[0]!=(626 if f==E else 118)): continue
            if any(c in C or c in L.occ for c in t.occ): continue
            L.merge(t); print('fort at',T); break
        else: print('no place',wx,wy)
    print(L.bill(),L.clash[:2]); return L
if __name__=='__main__':
    g=main(); w=[a.split(',') for a in sys.argv[1:] if ',' in a]; L=lay_(g,[(int(a),int(b),dict(S=S,E=E,W=W,N=N)[c]) for a,b,c in w])
    if 'go' in sys.argv: print(L.paste(g))
