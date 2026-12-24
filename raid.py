"""The spidertron clears every nest and worm in a box: it walks to 22 tiles off the nearest one, its robots put ten loaded turrets
12 tiles off, and take them up again when nothing is left in reach.  python challenge/raid.py X0 Y0 X1 Y1"""
from war import *; from spider import *; import math, json
def foes(g,b): return json.loads(g.lua("local o={} for _,v in pairs(game.surfaces.nauvis.find_entities_filtered{force='enemy',type={'unit-spawner','turret'},area={{%d,%d},{%d,%d}}}) do o[#o+1]={v.position.x,v.position.y} end rcon.print(#o>0 and helpers.table_to_json(o) or '[]')"%b))
def pos(g): return json.loads(g.lua(H+"rcon.print('['..v.position.x..','..v.position.y..']')"))
def pick(g):
    g.lua(H+"for _,e in pairs(s.find_entities_filtered{name='entity-ghost',ghost_name='gun-turret'}) do e.destroy() end for _,e in pairs(s.find_entities_filtered{name='gun-turret',position=v.position,radius=45}) do e.order_deconstruction('player') end")
    for _ in range(12):
        run(g,.1)
        if g.lua(H+"rcon.print(s.count_entities_filtered{name='gun-turret',position=v.position,radius=45})").strip()=='0': return
def raid(g,b,limit=25):
    for k in range(limit):
        F=foes(g,b); p=pos(g)
        if not F: print('clear',b); return
        e=min(F,key=lambda f:math.dist(f,p)); d=math.dist(e,p)
        if d>23: u=[(p[i]-e[i])/d for i in (0,1)]; print('to',e,go(g,e[0]+u[0]*22,e[1]+u[1]*22)); p=pos(g); d=math.dist(e,p)
        u=[(p[i]-e[i])/d for i in (0,1)]; r=put(g,int(e[0]+u[0]*12),int(e[1]+u[1]*12),10,12); n=len(F)
        for i in range(8):
            run(g,.12); m=len(foes(g,b))
            if m==n and i>2: break
            n=m
        pick(g); print(k,len(F),'->',n,trunk(g),flush=True)
if __name__=='__main__': g=main(); raid(g,tuple(map(int,sys.argv[1:5])))
