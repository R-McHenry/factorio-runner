"""Stone brick for the electric furnaces of the purple works: crosses of a requester chest and four steel furnaces, coal and stone from the same chest; and one magazine cell of s58 turned to requester chests. s60.py [go|more]   (more: two crosses again, run once)"""
from cluster import *; from g import *; import sys, mall
g=main(); P,C=stands(g); L=Layout()
Q=dict(request_filters=dict(sections=[dict(index=1,filters=[dict(index=1,name='stone',quality='normal',comparator='=',count=200),dict(index=2,name='coal',quality='normal',comparator='=',count=20)])]))
n=0
for y in range(36,88,2):
    for x in range(378,424,2):
        if n==2: break
        c=[(x+i,y+j) for i in range(9) for j in range(9)]
        if any(q in C or q in L.occ for q in c): continue
        n+=1; cx,cy=x+4,y+4; print('cross',cx,cy)
        L.at('requester-chest',cx,cy,**Q)
        for dx,dy,d,fx,fy,ox,oy,od,px,py in ((1,0,W,2,0,2,2,N,2,3),(-1,0,E,-3,-1,-3,-2,S,-3,-3),(0,1,N,-1,2,-2,2,E,-3,2),(0,-1,S,0,-3,2,-3,W,3,-3)):
            L.at('fast-inserter',cx+dx,cy+dy,d=d); L.at('steel-furnace',cx+fx,cy+fy,2,2); L.at('fast-inserter',cx+ox,cy+oy,d=od); L.at('passive-provider-chest',cx+px,cy+py)
        L.at('medium-electric-pole',cx+1,cy+1); L.at('medium-electric-pole',cx-1,cy-1)
print(L.clash[:3],L.bill())
if 'go' in sys.argv or 'more' in sys.argv:
    print(L.paste(g)); print(autowire(g))
    m=g.lua("local s=game.surfaces.nauvis for _,e in pairs(s.find_entities_filtered{type='assembling-machine',area={{376,30},{425,90}}}) do local r=e.get_recipe() if r and r.name=='firearm-magazine' then rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)) break end end").split()
    if m and 'go' in sys.argv:
        x,y=map(int,m); print(recipe(g,x,y,'requester-chest')); mall.request(g,(x-3,y),{'electronic-circuit':12,'advanced-circuit':8,'steel-chest':8})
