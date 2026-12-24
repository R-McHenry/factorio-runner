"""The city's own wells feed the fire ring: from the crude line of block (1,0) north under the street, then east along the north edge to the ring's end at (626,-100).
A fire turret burns 12 oil a second and the seed's wells gave 6 for the whole ring.  A turret every hundred cells also cuts the pipeline to lengths the game allows (320)."""
from s42 import *
def nrun(s,a,b,want):
    y=a[1]; r=[]
    for w in want:
        for d in sorted(range(-16,17),key=abs):
            k=w+d; cs=[(a[0]+k+i,y-j) for i in (0,1) for j in range(3)]+[(a[0]+k-1,y),(a[0]+k+2,y)]
            if all(s.free(c) for c in cs): r.append(k); break
        else: print('no place',w)
    old=s.L.at
    def at(name,x_,y_,*q,**k): return old('flamethrower-turret',x_,y-2,2,3,d=N) if name=='flamethrower-turret' else old(name,x_,y_,*q,**k)
    s.L.at=at; s.run(a,b,r,S); s.L.at=old
if __name__=='__main__':
    g=main(); P,C=stands(g); L=Layout(); s=Line(L,C); a=(284,-83)
    print('source',g.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{283,-84},{286,-80}}}) do rcon.print(e.name..' '..e.position.x..','..e.position.y) end"))
    y=-100
    for yy in (-100,-101,-102,-99,-103,-98):
        if (284,yy) not in C: y=yy; break
    L.at('pipe',*a); L.at('pipe',284,y); s.run(a,(284,y))
    if y!=-100: L.at('pipe',626,y); s.run((626,-100),(626,y))
    nrun(s,(284,y),(626,y),[40,120,200,280])
    if (626,y) not in L.occ: pass
    print('y',y,'bad',s.bad,'on',[c for c in L.occ if c in C],L.clash[:3],L.bill())
    if 'go' in sys.argv: print(L.paste(g))
