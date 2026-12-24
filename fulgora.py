"""Fulgora, one island (the scrap at -60..-32, -131..-84; its vault at -41,-100). Three layouts: landing camp, scrap works, science.
Scrap works: drill -> recycler -> belt; the belt feeds a ring; hands lift what is wanted into chests with a stock limit, recyclers inside the ring eat the rest."""
from gen import *
from s04 import A2
P="passive-provider-chest"; F="fast-inserter"; CH="chemical-plant"; EM="electromagnetic-plant"; R="recycler"; REQ="requester-chest"; ST="storage-chest"
BX=-57; PUMP="W"
Bl=-103                      # the scrap belt's row
def hand(l,*a,**k): return l.hand(*a,kind=F,**k)
def fresh():
    for f in (PF,WF): open(f,"w").write("[]")      # another planet: no poles stand there yet
def camp():
    l=L("fulgora_camp"); l.add("cargo-landing-pad",-31,-124,"N")
    for x,y in ((-26,-100),(-62,-90)): l.add("roboport",x,y)
    for x,y in ((-36,-128),(-26,-128),(-23,-116),(-52,-128),(-70,-114),(-70,-96),(-68,-84),(-46,-74),(-28,-92),(-30,-78),(-50,-88)): l.add("lightning-rod",x,y)
    for x,js in ((-30,range(7)),(-28,range(3,7))):
        for j in js: l.add("accumulator",x,-117+2*j)
    for x in range(-50,-37,2):
        for y in (-120,-118,-114,-112): l.add("accumulator",x,y)
    for y in (-119,-118,-117,-116): l.add(ST,-34,y); l.add(ST,-35,y)
    l.req(-30,-101,{"construction-robot":20}); hand(l,-29,-101,"W")      # robots into the port: a hand does it, a carry of builders by builders never came
    for p in ((-36,-127),(-27,-127),(-25,-117),(-26,-109),(-28,-117),(-35,-120),(-28,-103),(-28,-94),(-43,-124),(-51,-127),(-58,-122),(-64,-116),(-70,-111),(-71,-106),(-70,-101) if 0 else (-72,-99),(-68,-94),(-61,-94),(-48,-116),(-41,-116)): l.pole(*p)
    l.save()
UNITS=[-33-3*i for i in range(7)]
def scrap():
    l=L("fulgora_scrap"); xe=-31; w=-71; b=Bl+6
    for x in UNITS:
        l.add("electric-mining-drill",x,Bl-6,"S"); l.add(R,x-1,Bl-3,"S"); l.add("electric-mining-drill",x,Bl+6,"N"); l.add(R,x,Bl+3,"N")
    for x in UNITS[::2]+[UNITS[-1]]: l.pole(x+1,Bl-3); l.pole(x+1,Bl+3)
    l.belt((xe,Bl),(-52,Bl)); l.belt((-53,Bl),(-53,Bl)) if 0 else l.add('transport-belt',-53,Bl,'S'); l.add('transport-belt',-53,Bl+1,'W'); l.belt((-54,Bl),(w+1,Bl)); l.belt((w,Bl),(w,b-1),); l.belt((w,b),(-55,b)); l.belt((-54,b),(-54,Bl+1))
    TOP=[("holmium-ore",None),("processing-unit",None),("low-density-structure",None),("advanced-circuit",500),("battery",800),("steel-plate",1500),("ice",400),("stone",400),("solid-fuel",500),("concrete",1500),("iron-gear-wheel",300),("copper-cable",200)]
    for i,(n,k) in enumerate(TOP): x=-56-i; hand(l,x,Bl-1,"S",only=[n],limit=(n,k) if k else None); l.add(P,x,Bl-2)
    for i,(n,k) in enumerate((("iron-plate",600),("copper-plate",300),("plastic-bar",300),("electronic-circuit",600))): x=-56-i; hand(l,x,b+1,"N",only=[n],limit=(n,k)); l.add(P,x,b+2)
    # a recycler's hands take only what the sorters upstream of them have had their pick of
    JUNK=[["iron-gear-wheel+","stone+","ice+","concrete+","solid-fuel+"],["copper-cable+","stone-brick+","iron-ore+","iron-gear-wheel+","concrete+"]]
    V=[["iron-gear-wheel","stone-brick","iron-ore","iron-plate","copper-cable"],["iron-gear-wheel","advanced-circuit","electronic-circuit","copper-plate","plastic-bar"],["battery","steel-plate","ice","iron-gear-wheel","iron-plate"],
       ["stone","solid-fuel","concrete","ice","steel-plate"],["solid-fuel","concrete","iron-gear-wheel","stone","battery"]]
    for i,v in enumerate(V): x=-57-3*i; hand(l,x,Bl+1,"N",only=v); hand(l,x-1,Bl+1,"N",only=JUNK[i-3] if i>2 else v); l.add(R,x-1,Bl+3,"S"); l.pole(x+1,Bl+2)
    # what came out better than normal: the useful into chests, the junk to the last recyclers
    Q=[["processing-unit+","advanced-circuit+","electronic-circuit+","low-density-structure+","battery+"],["steel-plate+","iron-plate+","copper-plate+","plastic-bar+","holmium-ore+"]]
    for i,x in enumerate((-68,-69,-70)): hand(l,x,Bl-1,"S",only=Q[i%2]); l.add(P,x,Bl-2)
    for i,x in enumerate((-62,-63,-65,-66)): hand(l,x,b+1,"N",only=Q[i%2]); l.add(P,x,b+2)
    l.pole(-64,b+1); l.pole(-71,Bl-2)
    for x in (-56,-62,-68): l.pole(x+1 if x==-56 else x,Bl-3)
    l.pole(-60,b+1); l.pole(-55,b+2); l.save()
X0,Y=-58,-77; X1,X2,X3=X0+5,X0+10,X0+16
def works(plants=True):
    l=L("fulgora_works")
    def box(x,y,d,items,hx,hy): l.req(x,y,items); hand(l,hx,hy,d)
    # fluids
    pipes(l,(X0+2,Y-11),(X2+2,Y-11)); pipes(l,(X0+2,Y-7),(X0+2,Y)); pipes(l,(X0+1,Y-7),(X0-3,Y-7))
    pipes(l,(X0,Y+2),(X1+2,Y+2),(X1+2,Y-1)); pipes(l,(X2+2,Y-7),(X2+3,Y-7),(X2+3,Y)); pipes(l,(X2+4,Y-7),(X2+6,Y-7),(X2+6,Y-8))
    pipes(l,(X0-3,Y),(-62,Y),(-62,-79),(-65,-79),(-65,-93),(X2+4,-93),(X2+4,Y-11)); l.add("offshore-pump",-66,-79,PUMP)
    # makers
    for x,y,r,it in ((X0+3,Y-13,"ice-melting",{"ice":20}),(X0+3,Y-9,"holmium-solution",{"holmium-ore":20,"stone":10})):
        l.add(CH,x,y,"N",recipe=r); box(x+3,y,"E",it,x+2,y)
    l.add(CH,X2+3,Y-9,"N",recipe="heavy-oil-cracking")
    l.add(A2,X0-3,Y-5,"N",recipe="holmium-plate"); hand(l,X0-5,Y-5,"E",limit=("holmium-plate",700)); l.add(P,X0-6,Y-5)
    l.add(A2,X2+6,Y-10,"S",recipe="rocket-fuel"); box(X2+9,Y-10,"E",{"solid-fuel":30},X2+8,Y-10); hand(l,X2+8,Y-9,"W",limit=("rocket-fuel",200)); l.add(P,X2+9,Y-9)
    for x,d,r,it,o in ((X0,"N","electrolyte",{"stone":20},None),(X1,"S","electromagnetic-science-pack",{"supercapacitor":4,"accumulator":4},("electromagnetic-science-pack",2000)),
                   (X2,"N","supercapacitor",{"battery":10,"electronic-circuit":20,"holmium-plate":10,"superconductor":10},("supercapacitor",30)),
                   (X3,"N","superconductor",{"copper-plate":10,"plastic-bar":10,"holmium-plate":10},("superconductor",60))):
        if plants: l.add(EM,*((x,Y) if d=="N" else (x-1,Y-1)),d,recipe=r)      # turned south, an even piece's anchor moves one cell
        q=x-1 if x==X0 else x-2; box(q,Y-4,"N",it,q,Y-3)
        if o: hand(l,x-1,Y-3,"S",limit=o); l.add(P,x-1,Y-4)
    # item makers in a row to the east: accumulators, electromagnetic plants
    for i,(r,it,lim) in enumerate((("accumulator",{"iron-plate":8,"battery":20},80),("accumulator",{"iron-plate":8,"battery":20},80),(EM,{"steel-plate":50,"processing-unit":50,"holmium-plate":150,"refined-concrete":50},4),
        ("rocket-silo",{"steel-plate":1000,"concrete":1000,"processing-unit":200,"electric-engine-unit":200,"pipe":100},1))):
        y=Y-1-5*i; x=X2+11
        l.add(A2,x,y,recipe=r); box(x+3,y-1,"E",it,x+2,y-1); hand(l,x+2,y+1,"W",limit=(r,lim)); l.add(P,x+3,y+1)
    for p in ((X0+1,Y-3),(X1+1,Y-3),(X2+1,Y-3),(X0-5,Y-4),(X0+5,Y-11+1),(X0+5,Y-7),(X2+1,Y-9),(X2+8,Y-8),(X2+8,Y-3),(X2+13,Y-1),(X2+13,Y-6),(X2+13,Y-11),(X2+13,Y-16),(X0+5,Y-14)): l.pole(*p)
    l.save()
def steam():
    """the surplus solid fuel burnt under water from surplus ice: two boilers, four engines, 3.6 MW day and night"""
    l=L("fulgora_steam"); l.add(CH,-56,-118,"N",recipe="ice-melting"); pipes(l,(-57,-116),(-57,-115)); hand(l,-56,-116,"S"); l.req(-56,-115,{"ice":30})
    for y in (-113,-110):
        l.add("boiler",BX,y,"W"); hand(l,-56,y,"E"); l.req(-55,y,{"solid-fuel":10})
        for x in (-61,-66): l.add("steam-engine",x,y,"E")
    for p in ((-55,-116),(-55,-111),(-59,-115),(-64,-108)): l.pole(*p)
    l.save()
    l=L("fulgora_accu")
    for x in range(-48,-35,2):
        for y in (-131,-129,-126): l.add("accumulator",x,y)
    for y in range(-112,-103,2): l.add("accumulator",-23,y)
    l.pole(-47,-125); l.pole(-39,-128) if 0 else l.pole(-44,-128); l.pole(-37,-125) if 0 else l.pole(-37,-128)
    l.save()
def silo():
    l=L("fulgora_silo"); x,y=-29,-87; l.add("rocket-silo",x,y,"N",recipe="rocket-part")
    for i,(n,k) in enumerate((("processing-unit",20),("low-density-structure",20),("rocket-fuel",20))): l.req(x-3+i,y+6,{n:k}); hand(l,x-3+i,y+5,"S")
    l.pole(x+1,y+5); l.save()
if __name__=="__main__":
    import shutil
    for f in (PF,WF): shutil.copy(f,f+".keep")
    fresh(); camp(); scrap(); works(); silo(); steam()
    for f in (PF,WF): os.replace(f+".keep",f)
