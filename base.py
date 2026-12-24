"""The base as drawn, stage by stage. Each function draws one stage into the world; play.py builds them in the game."""
from fac import *
w=World()
MP='medium-electric-pole'; SP='small-electric-pole'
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
    w.put('lab',*LABS0[0])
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
            if not all(w.free(c) for c in w.tiles('electric-mining-drill',x,y)): continue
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
BUS={'brick':16,'gc':19,'fe1':22,'fe2':25,'cu1':28,'cu2':31,'steel':34,'chem':13}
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
def kilns_out():
    w.begin('kilns_out')
    for k in KILN: w.take(*k)
S2=[lambda:(kilns_out(),benches(3,7)),lambda:(coal1(),w.poles(),iron1(),w.poles()),lambda:(fe_out(),w.poles()),pits_out,lambda:(stone1(),w.poles()),lambda:(cu1(),w.poles()),pits_out2]
# ---- the bus and what hangs on it
END={}
def lane(name,x0,x1,k='yellow'):
    w.reserved-={(x,BUS[name]) for x in range(x0-1,x1+1)}
    w.b(x0,BUS[name],E,x1-x0+1,k); END[name]=x1
def tap(name,x,side='N',k='yellow'):
    """a splitter in the lane; returns the first free cell of the branch (its feeder faces east)"""
    y=BUS[name]; w.take(x,y); w.split(x,y-1 if side=='N' else y,E,k); return (x+1,y-1 if side=='N' else y+1)
def lanes(x,y,d,L=None,R=None,k='yellow',**kw):
    """first tile of a belt with an item a lane: L=(cell,dir it is fed from) comes in on the left lane, R on the right"""
    w.b(x,y,d,1,k); l,r=V[left(d)],V[right(d)]
    for s,v,dd in ((L,l,right(d)),(R,r,left(d))):
        if s: w.reserved.add((x+v[0],y+v[1]))
    for s,v,dd in ((L,l,right(d)),(R,r,left(d))):
        if s: w.reserved.discard((x+v[0],y+v[1])); w.route(s[0],s[1],(x+v[0],y+v[1]),dd,k,**kw)
def asm(x,y,r,am="assembling-machine-1",d=N,**kw): return w.put(am,x,y,d,recipe=r,**kw)
def gcblock(X=42,Y=0,n=8):
    """copper belt, cable makers handing straight down to circuit makers, iron belt, circuit belt"""
    w.begin('gc'); w.reserved|={(x,y) for x in range(46,400) for y in BUS.values() if y!=BUS['gc'] or x>68}|{(x,BUS['fe2']) for x in range(30,46)}|{(x,BUS['cu2']) for x in range(30,46)}
    w.b(X,Y,E,3*n); w.b(X,Y+10,E,3*n); w.b(X,Y+11,E,3*n)
    for i in range(n):
        x=X+3*i
        w.ins(x,Y+1,S); w.ins(x+1,Y+1,S); asm(x,Y+2,'copper-cable')
        for j in range(2): w.ins(x+j,Y+5,S,'fast-inserter')
        asm(x,Y+6,'electronic-circuit'); w.ins(x,Y+9,N); w.ins(x+1,Y+9,S,'long-handed-inserter')
    w.ins(66,12,S); w.put('passive-provider-chest',66,13,bar=11)
    a=tap('fe1',38); w.route(a,E,(X-1,Y+10),E)
    a=tap('cu1',36); w.route(a,E,(X-1,Y),E)
    lane('gc',69,125); w.route((X+3*n,Y+11),E,(68,BUS['gc']),E)
def science1(X=70,n=8):
    """green over red, one belt of packs between; gears, belts and inserters made to their east"""
    w.begin('sci1'); lane('fe1',46,125); lane('cu1',46,125); w.put('roboport',90,-16); w.poles(SP)
    w.b(X,0,W,0); w.b(X+3*n-1,0,W,3*n); w.b(X+3*n-1,12,W,3*n); w.b(X+3*n-1,6,W,3*n)
    for i in range(n):
        x=X+3*i
        w.ins(x,1,S); w.ins(x+1,1,S); asm(x,2,'logistic-science-pack'); w.ins(x+1,5,S)
        w.ins(x,11,N); w.ins(x+1,11,N); asm(x,8,'automation-science-pack'); w.ins(x+1,7,N)
    # gears
    J=X+3*n+6  # 100
    w.b(J-1,12,E,12)
    for i in range(4): asm(J+3*i,8,'iron-gear-wheel'); w.ins(J+3*i,11,N); w.ins(J+3*i+1,11,N); w.ins(J+3*i+1,7,N)
    w.b(J+11,6,W,12)                                       # gears west to x 98
    a=tap('fe1',J-6); w.route(a,E,(J-2,12),E)
    # the small mall: [gear|iron] near, circuits far
    M=['transport-belt','inserter','assembling-machine-1','electric-mining-drill']
    w.b(J,-9,E,17); w.b(J,-10,E,17)
    for i,r in enumerate(M):
        x=J+4*i; w.ins(x,-8,S); w.ins(x+2,-8,S)
        if i: w.ins(x+1,-8,S,'long-handed-inserter')
        asm(x,-7,r)
        w.ins(x+2,-4,S); w.put('passive-provider-chest',x+2,-3,bar=(9,7,2,3)[i])
    w.ins(J,-4,S); w.ins(J+4,-4,S); 
    w.b(J,-3,W,1); w.b(J+4,-3,S,1)
    lanes(X+3*n,0,W,L=((J+4,-2),S),R=((J-1,-3),W))
def sci1_nets(X=70,n=8):
    J=X+3*n+6
    # gears: a splitter for red, the rest to the mall
    w.split(J-1,5,W)                                       # 97, rows 5 and 6
    c=tap('cu1',J-10)
    lanes(X+3*n,12,W,L=((J-2,6),W),R=(c,E))
    f=tap('fe1',J+4); w.b(J-2,-9,E,2); lanes(J-3,-9,E,L=((J-2,5),W),R=(f,E))
    g=tap('gc',J+9); w.route(g,E,(J-1,-10),E)
LX,LY=50,40
LAB=[(LX+3*i,y) for i in range(10) for y in (LY,LY+7)]
def labs1():
    w.begin('labs1'); w.b(LX,LY+4,E,30); w.b(LX,LY+5,E,30)
    for i in range(10):
        x=LX+3*i
        w.put('lab',x,LY); w.ins(x,LY+3,N); w.ins(x+1,LY+3,N,'long-handed-inserter'); w.put('lab',x,LY+7); w.ins(x,LY+6,S); w.ins(x+1,LY+6,S,'long-handed-inserter')
    w.route((69,6),W,(LX-1,LY+4),E)
def halves():
    w.begin('halves'); smelt(-32,52,24,W,sides=(1,),belts=False); smelt(-27,24,24,E,sides=(1,),belts=False)
S3=[lambda:(halves(),w.poles()),lambda:(gcblock(),w.poles()),lambda:(science1(),sci1_nets(),w.poles(SP)),lambda:(labs1(),w.poles(SP))]
STAGES=S2+S3
def iron2():
    """the other two iron lines, and a second row of 46 furnaces onto the bus's second iron lane"""
    w.begin('iron2')
    mine(70,pitch(-35,9),E,-35,0,'iron-ore'); mine(84,pitch(-34,8),E,-34,-3,'iron-ore')
    smelt(-30,37,23,W)
    w.take(16,42); w.ug(16,42,E,4)                                        # plates pass under the feeds, out at 21
    w.b(3,70,E,1)
def iron2_nets():
    w.take(3,70); lanes(3,70,E,L=((1,70),E),R=((-2,84),E))
    w.split(20,45,N); w.route((4,70),E,(20,46),N)
    w.split(18,43,W)                                       # coal, rows 43 and 44
    w.take(25,53); w.split(25,53,N); w.route((26,52),N,(19,43),W)
    w.route((17,43),W,(16,38),N); w.route((17,44),W,(16,46),S)
    w.route((20,44),N,(16,48),N); w.route((21,44),N,(16,36),S)
    w.route((22,42),E,(BX-1,BUS['fe2']),E); lane('fe2',BX,125)
S4=[lambda:(iron2(),iron2_nets(),w.poles(SP))]

def port6():
    w.begin('port6'); w.put('roboport',74,36)
KILNS=[]; PULL=[]
def bricks2():
    w.begin('bricks')
    for i in range(4):
        x=59+4*i; w.put('electric-mining-drill',x,-20,N); w.put('stone-furnace',x+1,-22); w.ins(x+1,-23,N); w.put('iron-chest',x+1,-24); PULL.append((x+1,-24,'stone-brick')); KILNS.append((x+1,-22))
def steel():
    """coal eastward, twenty-four furnaces of steel, the bus's steel lane and a chest off it"""
    w.begin('steel'); mine(51,pitch(36,8),E,36,65,'coal')
    X,Y=70,53; smelt(X,Y,12,E); w.take(X+23,Y+5); w.take(X+24,Y+5) if (X+24,Y+5) in w.occ else None
    w.split(X-4,Y+4,E)                                      # coal 66, rows 57/58
    w.route((66,51),E,(X-5,Y+5),E); w.route((X-3,Y+4),E,(X-1,Y+1),N); w.route((X-3,Y+5),E,(X-1,Y+9),S)
    a=tap('fe2',84,'S'); w.split(82,51,W); w.route(a,E,(83,51),W) 
    w.route((81,51),W,(X-1,Y-1),S); w.route((81,52),W,(X-1,Y+11),N)
    lane('steel',98,125); w.route((X+23,Y+5),E,(97,BUS['steel']),E); tapchest(99,'steel','steel-plate',bar=20,kind='iron-chest'); PULL.append((99,BUS['steel']-2,'steel-plate'))
OX=[16,24,32,40]; OY=-22                                    # refinery middles
CHEM={}
def oil():
    """three wells, four refineries on basic processing, plastic and sulfur on one belt to the bus"""
    w.begin('oil')
    for x,y in ((6,-10),(11,-10),(16,-10)): w.put('pumpjack',x-1,y-1,N); w.fport(x+1,y-2,'crude')
    for x in OX:
        w.put('oil-refinery',x-2,OY-2,N,recipe='basic-oil-processing')
        w.fport(x-1,OY+3,'water'); w.fport(x+1,OY+3,'crude'); w.fport(x-2,OY-3,'heavy'); w.fport(x,OY-3,'light'); w.fport(x+2,OY-3,'gas')
    # plastic north of the belt, sulfur south of it
    for x in (24,28):
        w.put('chemical-plant',x,-10,N,recipe='plastic-bar'); w.fport(x,-11,'gas'); w.fport(x+2,-11,'gas2'+str(x)); w.ins(x+1,-11,S); w.ins(x+1,-7,S,'fast-inserter')
    w.put('chemical-plant',26,-4,S,recipe='sulfur'); w.ins(27,-5,N); w.fport(28,-1,'water'); w.fport(26,-1,'gas')
    w.b(23,-12,E,8); w.b(24,-6,E,10)
    w.pipe([(7,-12),(12,-12),(17,-12)]+[(x+1,OY+3) for x in OX],'crude')
    w.pipe([(x+2,OY-3) for x in reversed(OX)],'gas'); w.pipe([(18,OY-3),(22,-15),(23,-15),(24,-15),(28,-15)],'gas'); w.pipe([(28,-15),(28,-11)],'gas',into=S); w.pipe([(24,-15),(24,-11)],'gas',into=S); w.pipe([(22,-15),(26,-1)],'gas',into=N)
    w.pipe([(-8,-8),(28,-1)],'water')
    w.fport(-8,-8,'water')
    w.route((34,-6),E,(127,5),E,avoid=box(112,-3,125,14))
    # coal: off the eastward line, over the bus
    w.take(63,51); w.split(63,50,E); w.route((64,50),E,(22,-12),E)
def arow(x,y,n,r,am='assembling-machine-1',near=1,far=1,out=True,flow=E):
    '''a row of machines under two belts (far y, near y+1), their packs on a belt under them (y+7)'''
    for i in range(n):
        X=x+3*i; asm(X,y+3,r,am)
        if near: w.ins(X,y+2,S)
        if far: w.ins(X+1,y+2,S,'long-handed-inserter')
        w.ins(X+1,y+6,S)
    if out: w.b(x if flow==E else x+3*n-1,y+7,flow,3*n)
def buslanes(x1,*names):
    for n in names: lane(n,END[n]+1,x1)
def port_moved():
    """the kit's ports are spent, new ones need blue science: the one at the iron rows goes east"""
    w.begin('port_moved'); w.take(-16,48); w.reserved|=box(130,-11,200,13); w.put('roboport',140,-16); w.poles(SP); w.reserved-=box(130,-11,200,12)
def redcirc(n=10):
    w.begin('redcirc'); buslanes(195,'fe1','cu1','gc','steel','fe2')
    # cable
    w.b(115,10,E,9); w.b(115,4,E,10); w.ug(125,4,E,3); w.b(130,4,E,3*n)
    for i in range(3): x=115+3*i; asm(x,6,'copper-cable'); w.ins(x,9,N,'fast-inserter'); w.ins(x+1,5,N,'fast-inserter'); w.ins(x+2,5,N,'fast-inserter')
    a=tap('cu1',112); w.route(a,E,(114,10),E)
    a=tap('gc',122); w.route(a,E,(124,5),N)
    w.b(128,5,E,3*n+2); arow(130,4,n,'advanced-circuit')
def blue(B=166,n=10,m=10):
    """engines above, packs below; circuits come in from the west on one lane, engines on the other"""
    w.begin('blue')
    arow(B,4,n,'chemical-science-pack',flow=W); w.b(B-1,4,E,3*n+1); w.b(160,5,E,B-160+3*n)
    # pipes, gears
    w.b(B-24,-1,E,16)
    for x in (B-24,B-21): asm(x,-5,'pipe'); w.ins(x,-2,N); w.ins(x+1,-2,N); w.ins(x+1,-6,N)
    for x in (B-14,B-11): asm(x,-5,'iron-gear-wheel'); w.ins(x,-2,N); w.ins(x+1,-2,N); w.ins(x+1,-6,N)
    w.b(B-24,-7,E,7); w.b(B-14,-7,E,6)
    a=tap('fe1',B-28); w.route(a,E,(B-25,-1),E)
    arow(B,-9,m,'engine-unit',flow=W); w.b(B-1,-9,E,3*m+1); w.b(B-3,-8,E,3*m+3)
    a=tap('steel',B-10); lanes(B-4,-8,E,L=((B-8,-7),E),R=(a,E)); w.route((B-17,-7),E,(B-2,-9),E)
    # packs
    w.route((B-1,-2),W,(B-2,3),S); w.b(B-2,4,E,1); w.route((160,11),E,(B-3,4),E)
    w.take(LX-1,LY+5); w.put(SP,LX-2,LY+4)                  # a lab pole makes room for the second belt
    w.route((B-1,11),W,(LX-1,LY+5),E)
S7=[port_moved,lambda:(redcirc(),w.poles(SP)),lambda:(blue(),w.poles(SP))]
S6=[lambda:(oil(),w.poles(SP))]
S5=[lambda:(port6(),w.poles(SP),bricks2(),w.poles(SP)),lambda:(steel(),w.poles(SP))]
PRE=[S4,S5,S6,S7]
def copper2():
    """two more lines on the copper field, one onto each lane of the ore belt"""
    w.begin('copper2')
    mine(25,pitch(-58,6),E,-58,-39,'copper-ore'); w.b(-38,25,S,7)
    mine(39,pitch(-49,4),E,-49,-36,'copper-ore'); w.b(-35,39,N,7)
    w.ins(157,12,S); w.put('iron-chest',157,13); PULL.append((157,13,'advanced-circuit'))
NORTH=[(10,-44),(34,-44),(58,-40),(-14,-40),(82,-40),(106,-40),(130,-40),(154,-40),(178,-40)]
RING2=[(194,-22),(194,32),(-44,-6),(-46,12),(-44,50),(170,42),(146,42),(124,60),(-28,93),(-4,93),(20,90),(44,90),(68,90),(92,88),(112,80)]
GUNS=[]
def stands(name,places):
    '''four gun turrets a stand, on the free ground nearest to each place'''
    w.begin(name)
    for X,Y in places:
        c=min(((x,y) for x in range(X-14,X+15) for y in range(Y-14,Y+15) if all(w.free((x+i,y+j)) and (x+i,y+j) not in w.pointed and w.res.get((x+i,y+j)) is None for i in range(-1,5) for j in range(-1,5))),key=lambda c:(c[0]-X)**2+(c[1]-Y)**2)
        for i in (0,2):
            for j in (0,2): w.put('gun-turret',c[0]+i,c[1]+j); GUNS.append((c[0]+i,c[1]+j))
S8=[lambda:stands('guns1',NORTH),lambda:stands('guns2',RING2),lambda:(copper2(),w.poles(SP))]
PRE.append(S8)
def taps2():
    """more plates for the workshop: fast hands off the second iron lane"""
    w.begin('taps2')
    for x in (32,34,36): w.ins(x,BUS['fe2']-1,N,'fast-inserter'); w.put('passive-provider-chest',x,BUS['fe2']-2,bar=21)
def ports9():
    """new roboports from the workshop: the iron rows again, the south-east, the rocket works"""
    w.begin('ports9')
    for x,y in PORTS9: w.reserved-=box(x,y,x+3,y+3); w.put("roboport",x,y)
PORTS9=[(-16,48),(170,12),(186,38),(146,48),(232,20)]
S9=[lambda:(ports9(),w.poles(SP)),lambda:(taps2(),w.poles(SP))]
PRE.append(S9)
WETP={}                                             # recipe -> machine corners of the wet workshop
def advoil():
    """advanced processing: heavy and light cracked by overflow, solid fuel and rocket fuel, and the wet workshop (concrete, electric engines) fed by hand"""
    w.begin('advoil')
    for x in OX: w.occ[(x,OY)]['recipe']='advanced-oil-processing'
    Y=-36
    P=[('heavy-oil-cracking',14,'water','heavy','light'),('light-oil-cracking',22,'water','light','gas'),('light-oil-cracking',29,'water','light','gas')]
    for r,x,a,b,c in P:
        w.put('chemical-plant',x,Y,N,recipe=r); w.fport(x,Y-1,a); w.fport(x+2,Y-1,b); w.fport(x,Y+3,c); w.fport(x+2,Y+3,'no'+str(x))
    Z=-33
    for i,x in enumerate((45,49)):
        w.put('chemical-plant',x,Z,N,recipe='solid-fuel-from-light-oil'); w.fport(x,Z-1,'light'); w.fport(x+2,Z-1,'nol'+str(x)); w.ins(x+1,Z+3,S)
    # rocket fuel: solid fuel on a belt under the plants, the fuel on the belt under that
    w.b(45,Z+4,E,19)
    for x in (53,57,61): asm(x,Z,'rocket-fuel','assembling-machine-2'); w.fport(x+1,Z-1,'light'); w.ins(x,Z+3,N); w.ins(x+2,Z+3,S,'long-handed-inserter')
    w.b(53,Z+5,E,12)
    # the wet workshop
    for x,r,f in ((-2,'electric-engine-unit','lube'),(3,'electric-engine-unit','lube'),(-2,'concrete','water')):
        y=-36 if f=='lube' else -26
        asm(x,y,r,'assembling-machine-2'); w.fport(x+1,y-1,f); w.ins(x+1,y+3,S); w.put('passive-provider-chest',x+1,y+4,bar=11); WETP.setdefault(r,[]).append((x,y))
    w.put('chemical-plant',8,Y,N,recipe='lubricant'); w.fport(8,Y-1,'heavy'); w.fport(10,Y-1,'nolu'); w.fport(8,Y+3,'lube'); w.fport(10,Y+3,'nolv')
def advoil_nets():
    w.strict=True
    for x in OX: w.pug(x-2,-25,x-2,-27,'heavy'); w.pug(x,-25,x,-29,'light')
    w.pipe([(14,-28),(38,-28)],'heavy',ugc=99); w.pipe([(16,-30),(40,-30)],'light',ugc=99)
    for x in (14,22,29): w.pug(x,-37,x,-39,'water')
    w.pipe([(14,-40),(29,-40)],'water',ugc=99)
    w.pipe([(14,-28),(16,-37),(8,-37)],'heavy')
    w.pipe([(16,-30),(14,-33)],'light'); w.pipe([(24,-30),(24,-37),(31,-37)],'light'); w.pipe([(40,-30),(45,-34),(49,-34),(54,-34),(58,-34),(62,-34)],'light')
    w.pipe([(18,-25),(22,-33),(29,-33)],'gas')
    w.pipe([(28,-1),(15,OY+3)],'water'); w.pipe([(x-1,OY+3) for x in OX],'water')
    w.pipe([(15,OY+3),(14,-40)],'water')
    w.pipe([(8,-33),(4,-37),(-1,-37)],'lube'); w.pipe([(-8,-8),(-1,-27)],'water')
    w.strict=False
only=lambda i:dict(use_filters=True,filters=[{'index':1,'name':i,'quality':'normal','comparator':'='}])
SILO=(222,8)
def works():
    """structures over processing units, one belt of parts between them to the silo's hands; acid at the end of the sulfur"""
    w.begin('works'); w.reserved={c for c in w.reserved if c[0]<196}
    for c in ((203,10),(210,12),(217,14),(224,15)): w.take(*c)
    X=203
    w.b(196,5,E,39)                                            # plastic | sulfur, far belt, on to the acid plant
    w.b(X,6,E,15)                                              # copper | steel
    for i in range(4):
        x=X+4*i; asm(x,8,'low-density-structure','assembling-machine-2'); w.ins(x,7,S,'fast-inserter'); w.ins(x+1,7,S,'long-handed-inserter'); w.ins(x+1,11,S)
    w.b(X,12,E,17); w.b(220,12,S,5)
    for i in range(3):
        x=X+4*i; asm(x,14,'processing-unit','assembling-machine-2',d=S); w.ins(x+1,13,N); w.ins(x,17,N); w.ins(x+2,17,N,'long-handed-inserter'); w.fport(x+1,17,'acid')
    w.b(X,18,E,11); w.b(X,19,E,11)                             # red circuits near, circuits far
    w.put('chemical-plant',233,7,N,recipe='sulfuric-acid'); w.fport(233,6,'water'); w.fport(235,6,'noa'); w.fport(233,10,'acid'); w.fport(235,10,'nob')
    w.ins(234,6,S); w.ins(236,8,W)
    w.ins(198,3,N,**only('engine-unit')); w.put('iron-chest',198,2,bar=5); w.b(196,4,E,3)
    # chests the robots empty: parts for the silo's own bill
    for x,i in ((217,'low-density-structure'),(219,'processing-unit')): w.ins(x,13,S,**only(i)); w.put('iron-chest',x,14,bar=9); PULL.append((x,14,i))
    PULL.append((198,2,'engine-unit'))
def silo():
    w.begin('silo'); sx,sy=SILO; w.put('rocket-silo',sx,sy,recipe='rocket-part')
    for y in (13,15): w.ins(221,y,E,'fast-inserter')
    w.ins(221,14,E,'fast-inserter')
    w.b(222,6,E,9); w.ins(225,7,S); w.ins(227,7,S)
    w.ins(231,13,W); w.put('iron-chest',232,13)
def works_nets():
    w.stage='works'
    w.b(196,19,E,7); w.b(200,6,E,3); w.b(200,7,N,1); lanes(200,8,N,L=((196,28),E),R=((196,34),E))
    w.route((199,4),E,(202,18),E)
    w.route((196,22),E,(237,8),N)
    w.route((65,-28),E,(221,6),E)
    w.strict=True
    for i in range(3): w.pug(204+4*i,20,204+4*i,17,'acid')
    w.pipe([(204,21),(212,21)],'acid',ugc=99); w.pipe([(233,10),(212,21)],'acid')
    w.pipe([(39,OY+3),(233,6)],'water',into=S)
    w.strict=False
S10=[lambda:(advoil(),advoil_nets(),w.poles(SP)),lambda:(works(),silo(),works_nets(),w.poles(SP))]
PRE.append(S10)
RING3=[(248,-10),(250,12),(250,38),(222,-22),(220,42)]
def orechest():
    """iron ore for concrete"""
    w.begin('orechest'); w.ins(8,76,N); w.put('iron-chest',8,75,bar=3); PULL.append((8,75,'iron-ore'))
S11=[lambda:(orechest(),w.poles(SP)),lambda:stands('guns3',RING3)]
PRE.append(S11)

BIG=[(48,-16),(48,-12)]
def bigs():
    """two assemblers fed from a chest, for the pieces no hand request can hold: a silo, a starter pack"""
    w.begin('bigs')
    for x,y in BIG:
        w.put('assembling-machine-2',x,y); w.ins(x-1,y+1,E,'fast-inserter'); w.put('iron-chest',x-2,y+1); w.ins(x+3,y+1,E); w.put('passive-provider-chest',x+4,y+1)
def fix1():
    '''two poles that join what stood dark: the acid plant's corner and the first lab'''
    w.begin('fix1'); w.put(SP,224,18); w.put(SP,*LABPOLE)
LABPOLE=(52,46)
S12=[lambda:(bigs(),w.poles(SP)),fix1]
PRE.append(S12)
RING4=[(-66,14),(-66,34),(-66,52),(-62,68),(-52,84),(-46,-20),(-30,-40),(-40,98)]
def magmill():
    """magazines off the small mall's iron, a chest of three hundred"""
    w.begin('magmill'); w.b(117,-9,E,4); w.ins(118,-8,S); w.ins(119,-8,S); asm(118,-7,'firearm-magazine'); w.ins(118,-4,S); w.put('passive-provider-chest',118,-3,bar=5)
def batteries():
    """two more machines of the wet workshop, on the acid"""
    w.begin('batteries')
    for x in (206,211):
        w.put('chemical-plant',x,27,N,recipe='battery'); w.fport(x,26,'acid'); w.fport(x+2,26,'nq'+str(x)); w.ins(x+1,30,S); w.put('passive-provider-chest',x+1,31,bar=11); WETP.setdefault('battery',[]).append((x,27))
    w.strict=True; w.pipe([(212,21),(211,26),(206,26)],'acid'); w.strict=False
S13=[lambda:(magmill(),w.poles(SP)),lambda:stands('guns4',RING4),lambda:(batteries(),w.poles(SP))]
PRE.append(S13)

KEEPERS=BENCH[7:10]
S14=[lambda:benches(7,10)]
PRE.append(S14)
def crossfeed():
    """the second iron lane feeds the first, whose rows of ore ran dry"""
    w.begin('crossfeed'); w.reserved-={(41,24),(42,24),(42,23)}; w.take(41,25); w.split(41,24,E); w.b(42,24,N,2)
def port_ne():
    w.begin('port_ne'); w.put('roboport',242,-14)
S15=[crossfeed,lambda:(port_ne(),w.poles(SP))]
PRE.append(S15)
def depot():
    """a store at the front: provider chests by the north-east port"""
    w.begin('depot'); [w.put('passive-provider-chest',x,-16) for x in (242,243,244,245)]
def port_wet():
    w.begin('port_wet'); w.put('roboport',7,-31)
S16=[depot,lambda:(port_wet(),w.poles(SP))]
PRE.append(S16)
RING5=[(262,-72),(286,-78),(306,-62),(308,-42),(286,-28),(258,-46)]
def mine_ne():
    """the north-east iron field: two pairs of drill lines, each pair one belt of ore, home to the two old smelters"""
    w.begin('mine_ne'); w.reserved={c for c in w.reserved if not(c[0]>196)}
    for b in (-63,-56,-49,-42): 
        xs=[x for x in pitch(270,10)]
        mine(b,xs,W,270,max(x for x in xs)+2,'iron-ore',least=6)
def mine_ne_out():
    # each pair merges on a splitter west of the field
    for a,b in ((-63,-56),(-49,-42)):
        m=(a+b)//2; w.split(266,m,W); w.route((269,a),W,(267,m),W); w.route((269,b),W,(267,m+1),W)
def ore_home():
    w.begin('ore_home')
    T=[(19,74),IRON2]
    for (x,y),m in zip(T,(-60,-46)):
        w.take(x,y); w.split(x,y,N)
        w.route((265,m),W,(x+1,y+1),N)
IRON2=(21,66)
S17=[lambda:(mine_ne(),mine_ne_out(),w.poles(SP)),lambda:stands('guns5',RING5),ore_home]
PRE.append(S17)
def tanks():
    """room for gas and light oil, so that heavy oil keeps coming when nobody burns the rest"""
    w.begin('tanks'); w.strict=True
    for x,net,to in ((20,'gas',(22,-33)),(27,'light',(24,-30))):
        w.put('storage-tank',x,-45,N); w.fport(x+2,-42,net); w.pipe([to,(x+2,-42)],net); w.fport(x,-46,net); w.fport(x-1,-45,net); w.fport(x+3,-43,net)
        w.put('storage-tank',x,-48,N) if 0 else None
    w.strict=False
S18=[tanks]
PRE.insert(PRE.index(S17),S18)
def flare():
    """surplus gas into solid fuel, a chest of it (the robots stoke the brick kilns with it)"""
    w.begin('flare'); w.strict=True
    w.put('chemical-plant',24,-50,N,recipe='solid-fuel-from-petroleum-gas'); w.fport(24,-51,'gas'); w.fport(26,-51,'nof'); w.pipe([(20,-46),(24,-51)],'gas'); w.ins(25,-47,S); w.put('iron-chest',25,-46); w.strict=False
S19=[lambda:(flare(),w.poles(SP))]
PRE.insert(PRE.index(S17),S19)
def coal2():
    """the first coal line on to the drills that still have coal, and four more"""
    w.begin('coal2'); w.take(44,58); w.b(56,58,W,14)
    for x in (50,53):
        for s,y in ((0,55),(1,59)):
            if all(w.free(c) for c in w.tiles('electric-mining-drill',x,y)): w.put('electric-mining-drill',x,y,S if s==0 else N)
S20=[lambda:(coal2(),w.poles(SP),w.put(SP,58,50))]
PRE.insert(PRE.index(S17),S20)

def port_mine():
    w.begin('port_mine'); w.put('roboport',290,-38)
S21=[lambda:(port_mine(),w.poles(SP))]
PRE.append(S21)
def dark(n):
    """poles set where the game showed something without power (dark.py found the places)"""
    def f():
        w.begin(f'dark{n}'); p=HERE+f'/data/dark{n}.json'
        if os.path.exists(p): [w.put(SP,*c) for c in json.load(open(p))]
    return f
S22=[dark(1)]
PRE.append(S22)
def plant2():
    """the kit's other exchangers and turbines north of the reactor: 40 MW"""
    w.begin('plant2'); X,Y=RX,RY; w.strict=False
    for x,y in ((-2,3),(-2,4),(-2,5),(-1,5),(0,5),(1,5),(2,3),(2,4),(2,5)): w.put('heat-pipe',X+x,Y-y)
    for x in (-3,1): w.put('heat-exchanger',X+x,Y-7,N); w.put('steam-turbine',X+x,Y-12,N); w.put('steam-turbine',X+x,Y-17,N)
    w.put('pipe',X,Y-6); w.fluid[(X,Y-6)]='water'; w.fport(X-4,Y-6,'water'); w.pipe([(X-5,Y-6),(X-4,Y-6)],'water')
S23=[lambda:(plant2(),w.poles(MP))]
PRE.append(S23)
def ports_far():
    """two ports before the mine, so that robots reach the nests beyond it"""
    w.begin('ports_far'); w.put('roboport',250,-80); w.put('roboport',313,-58)
S24=[lambda:(ports_far(),w.poles(SP))]
PRE.append(S24)
PAD=(34,-60)
RING6=[(276,-78),(296,-78),(316,-66),(316,-48),(262,-62),(76,96),(56,96),(100,92),(34,96),(-70,24)]
S25=[lambda:stands('guns6',RING6)]
PRE.append(S25)
def port_south():
    w.begin('port_south'); w.put('roboport',84,80)
S26=[lambda:(port_south(),w.poles(SP))]
PRE.append(S26)

BENCH2=[(x,y) for y in (54,62) for x in range(130,162,4)]
def shop2():
    """the second workshop: sixteen faster benches under the middle port, and taps off the bus's east end beside it"""
    w.begin('shop2')
    for x,y in BENCH2: w.put('assembling-machine-2',x,y); w.ins(x+1,y+3,S); w.put('passive-provider-chest',x+1,y+4)
    for lane,item,xs in (('fe1','iron-plate',(150,152,154,156,158)),('cu1','copper-plate',(150,152,154)),('gc','electronic-circuit',(150,152)),('steel','steel-plate',(150,152,154,156))):
        for x in xs: 
            if w.free((x,BUS[lane]-1)) or (x,BUS[lane]-1) in w.reserved: w.reserved-={(x,BUS[lane]-1),(x,BUS[lane]-2)}; w.ins(x,BUS[lane]-1,N,'fast-inserter'); w.put('passive-provider-chest',x,BUS[lane]-2,bar=13)
S27=[lambda:(shop2(),w.poles(SP))]
PRE.insert(PRE.index(S26),S27)

# the northern copper: ports up a corridor, the field, its ore home down the same corridor to the old copper smelters
# the north is a network of its own, 52 from the base's last port: robots sent from the base would fly straight over the nests at (55,-155).
# goods cross on one long hand, from an iron chest the base's robots fill to a provider chest the north's robots see
PN=[(12,-79),(14,-131),(16,-175)]; GATE=(20,-103)
def north(k):
    def f():
        w.begin(f'north{k}'); w.reserved=set() if k==1 else w.reserved; w.put('roboport',PN[k-1][0]-2,PN[k-1][1]-2)
        if k==2: x,y=GATE; w.put('iron-chest',x,y); w.ins(x,y-2,N,'long-handed-inserter'); w.put('passive-provider-chest',x,y-4); [w.put('storage-chest',x+2+i,-131) for i in range(3)]
    return f
def cu_mine():
    w.begin('cu_mine')
    Y=[y for (x,y),r in w.res.items() if r[0]=='copper-ore' and y<-100]; X=[x for (x,y),r in w.res.items() if r[0]=='copper-ore' and y<-100]
    bs=[min(Y)+3+7*i for i in range(4) if min(Y)+3+7*i<=max(Y)+3]
    xs=pitch(min(X)-1,6)
    for b in bs: mine(b,xs,W,min(X)-3,max(xs)+2,'copper-ore',least=5)
    x=min(X)-4; w.b(x,bs[0],S,bs[-1]-bs[0]+1)
    return x,bs[-1]
def cu_home():
    w.begin('cu_home'); x,y=[e['t'] for e in w.stages['cu_mine'] if e['n']=='transport-belt'][-1]
    for q in [e['t'] for e in list(w.ents) if e['n']=='electric-mining-drill' and e['t'][0] in (-40,-41,-39,-42,-43,-44) and 22<=e['t'][1]<=30]: w.take(*q)
    w.route((x,y+1),S,(-38,24),S)
RING7=[(6,-222),(44,-224),(32,-196),(44,-210),(24,-196),(21,-180),(42,-200),(28,-118),(-4,-150)]
S28=[lambda:(north(1)(),w.poles(SP)),lambda:(north(2)(),w.poles(SP)),lambda:(north(3)(),w.poles(SP)),lambda:(cu_mine(),w.poles(SP)),cu_home,lambda:stands('guns7',RING7)]
PRE.append(S28)
def cu_last():
    w.begin('cu_last'); w.put('electric-mining-drill',-38,35,E)
S29=[lambda:(cu_last(),w.poles(SP))]
PRE.append(S29)
PADAT=(128,-26)
def pad():
    """white science comes down here; robots carry it to the labs"""
    w.begin('pad'); w.put('cargo-landing-pad',*PADAT)
S30=[lambda:(pad(),w.poles(SP))]
PRE.append(S30)
def batteries2():
    """four more battery machines on the same acid: lasers eat twelve each"""
    w.begin('batteries2'); w.strict=True
    for x in (216,221,226,231):
        w.put('chemical-plant',x,27,N,recipe='battery'); w.fport(x,26,'acid'); w.fport(x+2,26,'nq'+str(x)); w.ins(x+1,30,S); w.put('passive-provider-chest',x+1,31,bar=11); WETP.setdefault('battery',[]).append((x,27))
    w.pipe([(215,24),(216,26),(221,26),(226,26),(231,26)],'acid'); w.strict=False
S31=[lambda:(batteries2(),w.poles(SP))]
PRE.append(S31)
def port_mid():
    w.begin('port_mid'); w.reserved=set(); w.put('roboport',56,-74)
S32=[lambda:(port_mid(),w.poles(SP))]
PRE.append(S32)
def port_join():
    """the nests between are gone: north and base are one network again"""
    w.begin('port_join'); w.reserved=set(); w.put('roboport',28,-108)
S33=[lambda:(port_join(),w.poles(SP))]
PRE.append(S33)
def steam():
    """the reactor's cells run out: boilers on solid fuel from the surplus gas, by the lake north of the base"""
    w.begin('steam'); w.reserved=set(); w.strict=False
    w.put('offshore-pump',*LAKE,W); w.fport(LAKE[0]+1,LAKE[1],'water')
    need=[w.ins(27,-49,E)]; w.route((28,-49),N,(10,-55),W); w.b(9,-55,W,11)
    T=[]
    for x in (-1,3,7,11):                       # north bank: water along its south edge
        w.put('boiler',x,-58,N); need.append(w.ins(x+1,-56,N)); need+=[w.put('steam-engine',x,y,N) for y in (-63,-68)]
        w.put('pipe',x-1,-57); w.fluid[(x-1,-57)]='water'
    for x in (-1,3,7):                          # south bank
        w.put('boiler',x,-53,S); need.append(w.ins(x+1,-54,S)); need+=[w.put('steam-engine',x,y,N) for y in (-51,-46)]
        w.put('pipe',x-1,-53); w.fluid[(x-1,-53)]='water'
    w.pipe([(-2,-57),(-2,-53)],'water'); w.pipe([(LAKE[0]+1,LAKE[1]),(-2,-57)],'water')
    w.poles(SP,targets=need)
LAKE=(-10,-56)
S34=[steam]
PRE.append(S34)
def coalplant():
    """thirteen boilers on coal, east of the smelters; burner hands, so that it starts again by itself after a blackout"""
    w.begin('coalplant'); w.reserved=set(); w.strict=False; need=[]
    w.take(60,51); w.split(60,50,E,output_priority='left'); 
    for x,t in ((61,'input'),(65,'output'),(66,'input'),(69,'output')): w.put('fast-underground-belt',x,50,E,type=t)
    for x in range(100,125,4):
        w.put('boiler',x,48,N); w.ins(x+1,50,N,'burner-inserter'); need+=[w.put('steam-engine',x,y,N) for y in (43,38)]
        w.put('pipe',x-1,49); w.fluid[(x-1,49)]='water'
    for x in range(100,121,4):
        w.put('boiler',x,53,S); w.ins(x+1,52,S,'burner-inserter'); need+=[w.put('steam-engine',x,y,N) for y in (55,60)]
        w.put('pipe',x-1,53); w.fluid[(x-1,53)]='water'
    w.pug(99,50,99,52,'water'); w.b(99,51,E,28); w.reserved|=box(96,47,98,48)|box(98,49,98,50)
    w.route((70,50),E,(98,51),E); w.reserved=set()
    w.pipe([(96,-4),(99,49)],'water')
    w.poles(SP,targets=need)
S35=[coalplant]
PRE.append(S35)
def gas_back():
    '''the gas goes back to sulfur and plastic: coal bears the load, the lake plant only burns what fuel it has'''
    w.begin('gas_back'); w.take(27,-49)
S36=[gas_back]
PRE.append(S36)

ISLE=[]
def island():
    """a grid of its own for the coal drills: the first boiler's two engines feed nothing else, so that an overload elsewhere never slows the coal"""
    w.begin('island'); w.reserved=set(); w.take(103,41); ISLE.clear()
    want=[(49,50),(43,50),(55,50),(62,50)]; a=(62,50); b=(99,42); import heapq
    d=lambda p,q:((p[0]-q[0])**2+(p[1]-q[1])**2)**.5
    free=[(x,y) for x in range(56,101) for y in range(30,68) if w.free((x,y)) and (x,y) not in w.pointed and (x,y) not in w.fluid]
    use=[(e['x'],e['y'],SIZE[e['n']][0]/2,SIZE[e['n']][1]/2,e['n']) for e in w.ents if SIZE[e['n']][2] in ELECTRIC]
    def load(p):
        c=[n for x,y,i,j,n in use if abs(p[0]+.5-x)<2.5+i and abs(p[1]+.5-y)<2.5+j]
        return 99 if any(n in('roboport','assembling-machine-2') for n in c) else sum(.5 if n=='lab' else .1 for n in c)
    cost={n:load(n) for n in free+[b]}
    q=[(0,a,(a,))]; seen=set(); path=None
    while q:
        c,p,h=heapq.heappop(q)
        if p==b: path=h; break
        if p in seen: continue
        seen.add(p)
        for n in free+[b]:
            if n not in seen and d(n,p)<=7.3: heapq.heappush(q,(c+1+cost[n]+.01*(7.3-d(n,p)),n,h+(n,)))
    for x,y in [(43,50),(49,50),(55,50)]+list(path): w.put(SP,x,y,isle=True); ISLE.append((x,y))
S37=[island]
PRE.append(S37)
def isle_wires(g):
    """the island's wire, pole to pole, and none to the rest"""
    P='{'+','.join(f'{{{x}+0.5,{y}+0.5}}' for x,y in ISLE)+'}'
    return g.lua(f"local P={P} local c=defines.wire_connector_id.pole_copper local L=nil local n=0 for _,p in pairs(P) do local e=s.find_entity('small-electric-pole',p) if e then e.get_wire_connector(c,true).disconnect_all() end end for _,p in pairs(P) do local e=s.find_entity('small-electric-pole',p) if e and L then if e.get_wire_connector(c,true).connect_to(L.get_wire_connector(c,true)) then n=n+1 end end L=e end rcon.print(n..' of '..#P-1)")
def isle_link():
    """the north bank's poles joined to the base again, clear of the island's engines"""
    w.begin('isle_link'); import heapq
    d=lambda p,q:((p[0]-q[0])**2+(p[1]-q[1])**2)**.5
    cut=[(int(e['x']),int(e['y'])) for e in w.ents if e['n']==SP and not e.get('isle') and 104<e['x']<126 and 36<e['y']<47]
    main={(int(e['x']),int(e['y'])) for e in w.ents if e['n']==SP and not e.get('isle') and 60<e['x']<135 and 0<e['y']<60}-set(cut)
    clear=lambda p:not(97<p[0]<106 and 34<p[1]<51)
    free=[(x,y) for x in range(90,132) for y in range(24,58) if w.free((x,y)) and (x,y) not in w.pointed and (x,y) not in w.fluid and clear((x,y))]
    q=[(0,c,(c,)) for c in cut]; seen=set()
    while q:
        c,p,h=heapq.heappop(q)
        if any(d(p,m)<=7.3 for m in main): [w.put(SP,*t) for t in h[1:]]; print('link',h); return
        if p in seen: continue
        seen.add(p)
        for n in free:
            if n not in seen and d(n,p)<=7.3: heapq.heappush(q,(c+1,n,h+(n,)))
S38=[isle_link]
PRE.append(S38)
