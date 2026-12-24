"""One command for a nest: roboports up to 40 tiles off, guards, a depot filled by robots, strikes until nothing stands, all taken back.
python challenge/campaign.py X0 Y0 X1 Y1      (the box the nest stands in; 'all': every nest within reach of the city)"""
from front import *; from cluster import *; from g import *; import math, json, sys
def foes(g,b): return json.loads(g.lua("local o={} for _,v in pairs(game.surfaces.nauvis.find_entities_filtered{force='enemy',type={'unit-spawner','turret'},area={{%d,%d},{%d,%d}}}) do o[#o+1]={v.position.x,v.position.y} end rcon.print(#o>0 and helpers.table_to_json(o) or '[]')"%tuple(b)))
def ports(g): return json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='roboport',force='player'}) do o[#o+1]={e.position.x,e.position.y} end rcon.print(helpers.table_to_json(o))"))
def chest(g,x,y): return json.loads(g.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='passive-provider-chest',position={%d.5,%d.5}}[1] local i=e and e.get_inventory(1) rcon.print('['..(i and i.get_item_count('gun-turret') or -1)..','..(i and i.get_item_count('%s') or -1)..']')"%(x,y,P_)))
def campaign(g,b):
    F=foes(g,b)
    if not F: return print('nothing in',b)
    R=ports(g); p,f=min(((p,f) for p in R for f in F),key=lambda q:math.dist(*q)); d=math.dist(p,f); print('nest',len(F),'nearest',f,'port',p,round(d)); chain=[]
    P,C=stands(g); cur=p
    while d>44:
        step=min(47,d-38); u=[(f[i]-cur[i])/d for i in (0,1)]; q=(round(cur[0]+u[0]*step),round(cur[1]+u[1]*step))
        q=min(((x,y) for x in range(q[0]-6,q[0]+5) for y in range(q[1]-6,q[1]+5) if all((x+i,y+j) not in C for i in range(-1,4) for j in range(4)) and math.dist((x+2,y+2),cur)<=49),key=lambda c:math.dist((c[0]+2,c[1]+2),q))
        chain.append(q); cur=(q[0]+2,q[1]+2); d=math.dist(cur,f)
        F2=foes(g,b); f=min(F2,key=lambda k:math.dist(k,cur)); d=math.dist(cur,f)
        if len(chain)>9: break
    if chain: port(g,*chain); run(g,1.5+len(chain)*.7)
    u=[(f[i]-cur[i])/d for i in (0,1)]; dep=(round(cur[0]-u[0]*5-3*u[1]),round(cur[1]-u[1]*5+3*u[0])); 
    def fill():
        depot(g,*dep,110,1100)
        for k in range(16):
            run(g,1); t,m=chest(g,*dep)
            if t>=70 and m>=700: break
        print('depot',t,m,'min',k+1,flush=True)
    strike(g,round(cur[0]+u[0]*8),round(cur[1]+u[1]*8),20,14); fill(); b=(min(b[0],int(f[0])-60),min(b[1],int(f[1])-60),max(b[2],int(f[0])+60),max(b[3],int(f[1])+60))
    for k in range(7):
        F=foes(g,b)
        if not F: break
        f=min(F,key=lambda q:math.dist(q,cur)); d=math.dist(f,cur); u=[(cur[i]-f[i])/d for i in (0,1)]; at=(round(f[0]+u[0]*12),round(f[1]+u[1]*12))
        if max(abs(at[0]-cur[0]),abs(at[1]-cur[1]))>52: print('out of reach',f); break
        strike(g,*at,64 if len(F)>2 else 24,12); last=None; still=0
        for i in range(14):
            run(g,.3); s=see(g,*b).split('\n'); n=len(foes(g,b))
            if n==0: break
            still=still+1 if n==last else 0; last=n
            if still>4: break
        print('strike',k+1,len(F),'->',n,s[-1],flush=True)
        g.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='entity-ghost',ghost_name='gun-turret'}) do e.destroy() end")
        if n: decon(g,at[0]-14,at[1]-14,at[0]+14,at[1]+14,['gun-turret']); run(g,.6); fill()
    left=foes(g,b); print('LEFT',len(left))
    if not left:
        x,y=cur; decon(g,x-60,y-60,x+60,y+60,['gun-turret']) if chain else None; decon(g,dep[0],dep[1],dep[0],dep[1]); run(g,1.5)
        for q in chain[::-1]: decon(g,q[0]-1,q[1],q[0]+3,q[1]+3,['roboport','big-electric-pole']); run(g,.4)
if __name__=='__main__':
    g=main()
    if sys.argv[1]=='all':
        while True:
            F=foes(g,(-250,-300,760,620)); R=ports(g); F=[f for f in F if min(math.dist(f,p) for p in R)<float(sys.argv[2] if len(sys.argv)>2 else 230)]
            if not F: print('no nests near'); break
            f=min(F,key=lambda q:min(math.dist(q,p) for p in R)); campaign(g,(int(f[0])-45,int(f[1])-45,int(f[0])+45,int(f[1])+45))
    else: campaign(g,tuple(map(int,sys.argv[1:5])))
    print(ammo.state(g))
