"""The base as drawn, stage by stage. Each function draws one stage into the world; play.py builds them in the game."""
from fac import *
w=World()
MP='medium-electric-pole'
def kit():
    w.begin('kit')
    w.put('roboport',6,6)
    for x in (7,11,15):
        for y in (14,18): w.put('solar-panel',x,y)
    w.put('accumulator',20,14); w.put('accumulator',20,18)
    for x,y in ((8,11),(10,14),(14,14),(10,18),(14,18),(21,13),(21,17)): w.put(MP,x,y)
    for x in (2,3,4):
        for y in (8,9): w.put('storage-chest',x,y)
RX,RY=-12,-14       # the reactor's middle
def plant():
    """The kit's reactor, two exchangers, four turbines. No requester: 100 cells lie in an iron chest, carried once by construction robots."""
    w.begin('plant'); X,Y=RX,RY
    w.put('nuclear-reactor',X-2,Y-2)
    w.put('iron-chest',X-4,Y); w.ins(X-3,Y,E); w.ins(X+3,Y,E); w.put('storage-chest',X+4,Y)
    for x,y in ((-2,3),(-2,4),(-2,5),(-1,5),(0,5),(1,5),(2,3),(2,4),(2,5)): w.put('heat-pipe',X+x,Y+y)
    for x in (-3,1):
        w.put('heat-exchanger',X+x,Y+6,S); w.put('steam-turbine',X+x,Y+8,S); w.put('steam-turbine',X+x,Y+13,S)
    w.put('pipe',X,Y+6); w.fluid[(X,Y+6)]='water'
    for c in ((X-4,Y+6),(X+4,Y+6)): w.fport(*c,'water')
    w.put('offshore-pump',-33,-33,N); w.fport(-33,-32,'water')
    w.pipe([(-33,-32),(X-4,Y+6)],'water',ugc=1e6)
    w.poles()
BENCH=[(x,y) for y in (1,-6) for x in (-7,-3,1,5,9)]
def benches(a,b):
    w.begin(f'bench{a}')
    for x,y in BENCH[a:b]:
        w.put('assembling-machine-1',x,y); w.ins(x+1,y+3,S); w.put('passive-provider-chest',x+1,y+4)
    w.poles()
def ports():
    w.begin('ports'); w.put('roboport',-16,48); w.put('roboport',24,41); w.poles()
PIT=[]
def burn(n0,n1,kind):
    """burner drills straight into stone furnaces, a hand and a chest behind each"""
    for i in range(n0,n1):
        if kind=='fe': x,y=-14+2*i,67
        w.put('burner-mining-drill',x,y,N); w.put('stone-furnace',x,y-2); w.ins(x,y-3,N); w.put('storage-chest' if i>3 else 'passive-provider-chest',x,y-4)
        PIT.append(((x,y),(x,y-2)))
def burners():
    w.begin('burners'); burn(0,6,'fe')
    for y in (36,39):      # copper, facing east
        w.put('burner-mining-drill',-38,y,E); w.put('stone-furnace',-36,y); w.ins(-34,y,E); w.put('passive-provider-chest',-33,y); PIT.append(((-38,y),(-36,y)))
    w.put('burner-mining-drill',38,52,E); w.put('burner-mining-drill',41,51,W); w.put('passive-provider-chest',40,52)
    w.poles()
KILN=[(17+3*i,-8) for i in range(8)]
def kilns():
    w.begin('kilns')
    for x,y in KILN: w.put('stone-furnace',x,y)
LABS0=[(18,0),(22,0)]
def labs0():
    w.begin('labs0')
    for x,y in LABS0: w.put('lab',x,y)
    w.poles()
def drawn(upto=99):
    """everything drawn up to here, in the order it was built"""
    steps=[kit,plant,lambda:benches(0,3),ports,burners,kilns,labs0]
    for s in steps[:upto]: s()
