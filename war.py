"""Nests cleared by turret creep: a cluster of gun turrets, ghosts with their magazines asked for, robots build and load them.
python challenge/war.py scout | put X Y [n] | watch MINUTES | take X0 Y0 X1 Y1"""
import sys; sys.path[:0]=['challenge/lib','challenge','.']
from cluster import *; from g import *
AMMO='firearm-magazine'
def put(g,x,y,n=9,mags=15):
    P,C=stands(g); L=Layout(); k=0; import math
    cand=sorted(((x+2*i,y+2*j) for i in range(-4,5) for j in range(-4,5)), key=lambda c: math.dist(c,(x,y)))
    for c in cand:
        if k==n: break
        if any((c[0]+i,c[1]+j) in C for i in (0,1) for j in (0,1)): continue
        L.at('gun-turret',*c,2,2,items=[dict(id=dict(name=AMMO),items=dict(in_inventory=[dict(inventory=1,stack=0,count=mags)]))]); k+=1
    return L.paste(g)
SC="""local s=game.surfaces.nauvis local a={{%d,%d},{%d,%d}} local e=s.find_entities_filtered{force='enemy',type={'unit-spawner','turret'},area=a} for _,v in pairs(e) do rcon.print(v.name..' '..math.floor(v.position.x)..','..math.floor(v.position.y)..' '..math.floor(v.health)) end
 rcon.print('units '..s.count_entities_filtered{force='enemy',type='unit',area=a}) local t,m=0,0 for _,v in pairs(s.find_entities_filtered{name='gun-turret',force='player',area=a}) do t=t+1 m=m+v.get_inventory(defines.inventory.turret_ammo).get_item_count() end
 rcon.print('turrets '..t..' mags '..m..' ghosts '..s.count_entities_filtered{name='entity-ghost',area=a}) local ks=game.forces.player.get_kill_count_statistics(s) rcon.print('kills '..serpent.line(ks.input_counts)..' losses '..serpent.line(ks.output_counts))"""
def scout(g,*b): return g.lua(SC%b)
if __name__=='__main__':
    g=main(); c=sys.argv[1]; a=[float(v) for v in sys.argv[2:]]
    if c=='put': print(put(g,int(a[0]),int(a[1]),*map(int,a[2:])))
    if c=='watch': run(g,a[0]); print(scout(g,*map(int,a[1:]))) 
    if c=='scout': print(scout(g,*map(int,a)))
    if c=='take': print(decon(g,*map(int,a),['gun-turret']))
    if c=='depot':     # a provider chest at the front, filled by robots through its own insert plan: turrets and magazines near at hand
        x,y,t,m=map(int,a); L=Layout(); pl=lambda n,k,st,s0: dict(id=dict(name=n),items=dict(in_inventory=[dict(inventory=1,stack=s0+i,count=min(st,k-st*i)) for i in range(-(-k//st))]))
        L.at('passive-provider-chest',x,y,items=[pl('gun-turret',t,50,0),pl('firearm-magazine',m,100,2)]); print(L.paste(g))
    if c=='calm': print(g.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='entity-ghost',ghost_name='gun-turret'}) do e.destroy() n=n+1 end rcon.print('ghosts off '..n)"))
