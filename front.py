"""The nests taken by massed turrets: a roboport and a depot at the front, then a whole group of turrets laid at once with piercing rounds.
python challenge/front.py port X Y | depot X Y T M | strike X Y N MAGS | see X0 Y0 X1 Y1 | wait MIN | take X Y R"""
from cluster import *; from g import *; import sys, math, json, ammo
P_='piercing-rounds-magazine'; F_='firearm-magazine'
def mag(g): return P_ if have(g,P_)[0]>200 else F_
def port(g,*c):
    L=Layout(); big=[p for p in stands(g)[0] if p[2]=='big-electric-pole']; last=None
    for x,y in c:
        L.at('roboport',x,y,4,4); b=L.add('big-electric-pole',x-1,y+1,0,2,2); p=last or min(big,key=lambda q:math.dist(q[:2],(x,y)))
        n=max(1,math.ceil(math.dist(p[:2],(x-1,y+1))/29)); prev=p[3] if last else None
        for k in range(1,n):
            q=(round(p[0]+(x-1-p[0])*k/n),round(p[1]+(y+1-p[1])*k/n)); e=L.add('big-electric-pole',*q,0,2,2)['entity_number']
            if prev: L.wires.append([prev,5,e,5])
            prev=e
        if prev: L.wires.append([prev,5,b['entity_number'],5])
        last=(x-1,y+1,'big',b['entity_number'])
    print(L.clash,L.paste(g))
def depot(g,x,y,t,m):
    k=mag(g); L=Layout()
    pl=lambda n,q,st,s0: dict(id=dict(name=n),items=dict(in_inventory=[dict(inventory=1,stack=s0+i,count=min(st,q-st*i)) for i in range(-(-q//st))]))
    L.at('passive-provider-chest',x,y,items=[pl('gun-turret',t,50,0),pl(k,m,100,-(-t//50))]); print(L.paste(g))
def strike(g,x,y,n,m):
    ammo.AMMO[0]=mag(g); L=ammo.group(g,x,y,n,m); print(ammo.AMMO[0],L.paste(g))
SEE="""local s=game.surfaces.nauvis local a={{%d,%d},{%d,%d}} local w,sp='','' for _,v in pairs(s.find_entities_filtered{force='enemy',type={'unit-spawner','turret'},area=a}) do local t=math.floor(v.position.x)..','..math.floor(v.position.y)..' ' if v.type=='turret' then w=w..v.name:sub(1,3)..t else sp=sp..t end end
 rcon.print('spawners '..sp..'| worms '..w..'| units '..s.count_entities_filtered{force='enemy',type='unit',area=a}) local t,m,z=0,0,0 for _,v in pairs(s.find_entities_filtered{name='gun-turret',force='player',area=a}) do t=t+1 local c=v.get_inventory(1).get_item_count() m=m+c if c==0 then z=z+1 end end
 rcon.print('turrets '..t..' mags '..m..' empty '..z..' ghosts '..s.count_entities_filtered{name='entity-ghost',area=a})"""
def see(g,*b): return g.lua(SEE%b).strip()
if __name__=='__main__':
    g=main(); c=sys.argv[1]; a=list(map(float,sys.argv[2:])); i=list(map(int,a))
    if c=='port': port(g,*zip(i[::2],i[1::2]))
    if c=='depot': depot(g,*i)
    if c=='strike': strike(g,*i)
    if c=='see': print(see(g,*i))
    if c=='wait': run(g,a[0])
    if c=='take': print(decon(g,i[0]-i[2],i[1]-i[2],i[0]+i[2],i[1]+i[2],['gun-turret','passive-provider-chest']))
    if c=='calm': print(g.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='entity-ghost',ghost_name='gun-turret'}) do e.destroy() n=n+1 end rcon.print('ghosts off '..n)"))
