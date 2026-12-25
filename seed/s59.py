"""The second steam plant, in the empty south half of block (0,-1): stacks of ten boilers standing on end, two engines behind each, coal from requester chests over a short belt, water off the first plant's main.
s59.py [go] [STACKS]"""
from cluster import *; from g import *; import sys
g=main(); P,C=stands(g); L=Layout(); N_=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 3
g.lua("for _,t in pairs(game.surfaces.nauvis.find_entities_filtered{type='tree',area={{166,-146},{219,-105}}}) do t.order_deconstruction('player') end")
Q=dict(request_filters=dict(sections=[dict(index=1,filters=[dict(index=1,name='coal',quality='normal',comparator='=',count=1500)])]))
X=[168,185,202][:N_]
def free(c): return c not in C and c not in L.occ
# water: from the head of the main at (159,-65) north by undergrounds, then the header on y=-106
def hop(x,a,b):
    """undergrounds in column x from y=a up to y=b, ends on free cells"""
    y=a
    while y>b:
        for e in range(max(b,y-10),y-1):
            if free((x,y)) and free((x,e)) and (e==b or free((x,e-1))): break
        else: raise SystemExit(f'no way at {x},{y}')
        L.at('pipe-to-ground',x,y,d=S); L.at('pipe-to-ground',x,e,d=N); y=e-1
hop(159,-66,-84); L.at('pipe-to-ground',159,-85,d=S); L.at('pipe-to-ground',159,-91,d=N); L.at('pipe-to-ground',159,-92,d=S); L.at('pipe-to-ground',159,-102,d=N); L.at('pipe-to-ground',159,-103,d=S); L.at('pipe-to-ground',159,-104,d=N); L.at('pipe',159,-105)   # under the street: its curves and rails stand on -101, -97..-93
L.at('pipe',159,-106)
for x in range(160,X[-1]+3):
    if x==164: L.at('pipe-to-ground',x,-106,d=W)
    elif x==166: L.at('pipe-to-ground',x,-106,d=E)
    elif x!=165: L.at('pipe',x,-106)
for x0 in X:
    for k in range(6):
        y=-107-7*k; L.at('medium-electric-pole',x0+8,y); L.at('medium-electric-pole',x0+1,y)
        if k==5: break
        L.at('pipe',x0+2,y)
        for t in (y-3,y-6):
            L.at('inserter',x0+1,t+1,d=W); L.at('boiler',x0+2,t,2,3,E); L.at('steam-engine',x0+4,t,5,3,E); L.at('steam-engine',x0+9,t,5,3,E)
    for y in range(-141,-107): L.at('transport-belt',x0,y,d=S)
    L.at('fast-inserter',x0,-142,d=N); L.at('requester-chest',x0,-143,**Q); L.at('fast-inserter',x0-1,-141,d=W); L.at('requester-chest',x0-2,-141,**Q)
L.at('roboport',195,-148,4,4); L.at('medium-electric-pole',195,-144); L.at('medium-electric-pole',195,-149)      # stacks two and three stood outside the robots' area
print(L.clash[:4],L.bill(),'on',[c for c in L.occ if c in C and True][:10])
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
