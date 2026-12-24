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
        w.put('assembling-machine-1',x,y); w.ins(x+1,y+3,S); w.put('passive-provider-chest' if a==0 else 'storage-chest',x+1,y+4)
    w.poles()
def ports():
    w.begin('ports'); w.reserved|=rows_to_be(); w.put('roboport',-16,48); w.put('roboport',24,41); w.poles()
PIT=[]
def rows_to_be():
    """cells the smelter rows will want: poles set earlier may stand only in the free cells of their hand rows"""
    r=set()
    for x,y,n in ((-32,52,24),(-30,37,23),(-27,24,24)):
        for i in range(-1,2*n+1):
            for j in range(11):
                if not(i%2 and j in(1,4,6,9) and 0<=i<2*n): r.add((x+i,y+j))
    return r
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
def mine(b,xs,flow,x0,x1,ore,sides=(0,1),least=3,skip=()):
    """drills either side of a belt on row b; xs: left tiles of the drills; belt from x0 to x1"""
    for x in xs:
        for s in sides:
            y=b-3 if s==0 else b+1
            if (x,s) in skip or sum(w.res.get((x+i,y+j),('',))[0]==ore for i in range(-1,4) for j in range(-1,4))<least: continue
            w.put('electric-mining-drill',x,y,S if s==0 else N)
    if flow==E: w.b(x0,b,E,x1-x0+1)
    else: w.b(x1,b,W,x1-x0+1)
def smelt(x,y,n,fd,sides=(0,1),fur='stone-furnace',belts=True):
    """two lines of n furnaces: an ore|coal belt outside each, plates on the belt between them, flowing east"""
    w.reserved-={(i,j) for i in range(x-1,x+2*n+1) for j in range(y,y+11)}
    if belts:
        for q in (y,y+10):
            if fd==E: w.b(x-1,q,E,2*n+1)
            else: w.b(x+2*n,q,W,2*n+1)
        w.b(x,y+5,E,2*n+1)
    for i in range(n):
        X=x+2*i
        if 0 in sides: w.ins(X,y+1,S); w.put(fur,X,y+2); w.ins(X,y+4,S)
        if 1 in sides: w.ins(X,y+9,N); w.put(fur,X,y+7); w.ins(X,y+6,N)
def pitch(a,n,p=7):
    return [a+p*(i//2)+3*(i%2) for i in range(n)]
def coal1():
    w.begin('coal1'); mine(58,pitch(36,4),W,24,42,'coal'); 
    w.b(23,58,W,4)                               # to x 20
    w.ins(31,57,N); chest(31,56,'coal',bar=6)
    w.split(19,57,W); # outputs at 18,57 and 18,58
def iron1():
    """the first iron line and the upper half of its smelter row"""
    w.begin('iron1'); mine(77,pitch(-37,10),E,-37,-1,'iron-ore')
    smelt(-32,52,24,W,sides=(0,))
    # ore: up the east side, a splitter, to the two starts of the row at 16,52 and 16,62
    w.route((0,77),E,(19,64),N); w.split(19,63,N)          # 19,63 and 20,63
    w.route((19,62),N,(16,63),N)
    w.route((20,62),N,(16,51),S)
    w.route((18,58),W,(16,61),S); w.route((18,57),W,(16,53),N)
BUS={'brick':16,'gc':19,'fe1':22,'fe2':25,'cu1':28,'cu2':31,'steel':34,'chem':37}
BX=30
def chest(x,y,item=None,kind=None,bar=None):
    k=kind or ('storage-chest' if item else 'passive-provider-chest'); kw={}
    if bar: kw['bar']=bar
    if k=='storage-chest' and item: kw['request_filters']={'sections':[{'index':1,'filters':[{'index':1,'name':item,'quality':'normal','comparator':'=','count':0}]}]}
    return w.put(k,x,y,**kw)
def tapchest(x,lane,item,bar=6,hand='inserter',kind=None):
    """a hand off a bus lane into a chest the robots build from"""
    w.ins(x,BUS[lane]-1,N,hand); chest(x,BUS[lane]-2,item,kind,bar)
def fe_out():
    w.begin('fe_out'); w.b(BX,BUS['fe1'],E,16); w.route((17,57),E,(23,40),N); w.route((23,39),N,(24,BUS['fe1']),E); w.b(25,BUS['fe1'],E,5)
    for x in (32,34): tapchest(x,'fe1','iron-plate',bar=11)
def cu1():
    w.begin('cu1'); mine(32,pitch(-58,6),E,-58,-35,'copper-ore'); smelt(-27,24,24,E,sides=(0,))
    w.split(-34,32,E)                                       # -34,32/33
    w.split(-30,28,E)
    w.route((-29,28),E,(-28,25),N); w.route((-29,29),E,(-28,33),S)
    # coal: a splitter on iron's line, through the strip between the rows, round the west end
    w.take(26,58); w.split(26,57,W); w.route((25,57),W,(-31,28),E,avoid=box(-30,20,24,36)|box(-35,20,-32,35))
    w.route((-33,32),E,(-28,23),S); w.route((-33,33),E,(-28,35),N)
    w.b(BX,BUS['cu1'],E,16); w.route((22,29),E,(BX-1,BUS['cu1']),E)
    for x in (32,34): tapchest(x,'cu1','copper-plate',bar=11,kind='passive-provider-chest')
def stone1():
    w.begin('stone1'); w.put('roboport',42,-10)
    for x in (60,63): w.put('electric-mining-drill',x,-14,S); w.put('electric-mining-drill',x,-10,N); chest(x+1,-11,'stone',bar=30)
def pits_out():
    w.begin('pits_out')
    for a,b in PIT[:6]: w.take(*a); w.take(*b); w.take(b[0],b[1]-1); w.take(b[0],b[1]-2)
def pits_out2():
    w.begin('pits_out2')
    for y in (36,39): w.take(-38,y); w.take(-36,y); w.take(-34,y); w.take(-33,y)
    w.take(38,52); w.take(41,51); w.take(40,52)
S2=[lambda:benches(3,7),lambda:(coal1(),w.poles(),iron1(),w.poles()),lambda:(fe_out(),w.poles()),pits_out,lambda:(stone1(),w.poles()),lambda:(cu1(),w.poles()),pits_out2]
