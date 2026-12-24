"""Swift: a ship without belts. Every turret, crusher and fuel plant is served by a hand from the hub (or a cargo bay, which is the hub's too).
Hub cells -4..3 both ways; two bays under it, cells y 4..7. Flies north."""
from gen import *
from s04 import A2
CHUNK={"iron":"metallic-asteroid-chunk","coal":"carbonic-asteroid-chunk","ice":"oxide-asteroid-chunk"}
def swift(name,panels=12,sides=(),mag="firearm-magazine"):
    s=Ship(name)
    for x in (-2,2): s.add("cargo-bay",x,6)
    # north: four turrets
    for x in (-3,-1,1,3): s.hub(x,-5,"S",only=[mag]); s.add("gun-turret",x,-6,"N")
    for k,(hx,d,tx,cx) in enumerate(((4,"W",6,6),(-5,"E",-6,-7))):
        back={"W":"E","E":"W"}[d]
        # a side: turret, collector, then a maker
        s.hub(hx,-3,d,only=[mag]); s.add("gun-turret",tx,-3,back)
        s.add("asteroid-collector",cx,-1,back,**{"chunk-filter":list(CHUNK.values())})
        for y,c in ((-2,"iron"),(-1,"coal"),(0,"ice")): s.hub(hx,y,back,only=[CHUNK[c]],when=(CHUNK[c],"<",15))
        # crushers under them, on the bay's flank
        o=1 if k==0 else -1
        for y,r in (((4,"metallic-asteroid-crushing"),(6,"carbonic-asteroid-crushing")) if k==0 else ((4,"metallic-asteroid-crushing"),(6,"oxide-asteroid-crushing"))):
            ch,out={"metallic-asteroid-crushing":("iron","iron-ore"),"carbonic-asteroid-crushing":("coal","carbon"),"oxide-asteroid-crushing":("ice","ice")}[r]
            s.add("crusher",(6 if k==0 else -6),y+1,"E",recipe=r); s.hub(hx,y,d,only=[CHUNK[ch]],when=(out,"<",200)); s.hub(hx,y+1,back)
    # plates and rounds
    s.add("electric-furnace",-7,2); s.hub(-5,1,"E",only=["iron-ore"],when=("iron-plate","<",200)); s.hub(-5,3,"W")
    s.add(A2,6,2,recipe=mag); s.hub(4,1,"W",only=["iron-plate"],when=(mag,"<",400)); s.hub(4,3,"E")
    # fuel: ice in the middle, the two halves beside it, pipes round to the one thruster
    CH="chemical-plant"
    s.add(CH,0,10,"N",recipe="ice-melting"); s.hub(0,8,"N",only=["ice"])
    s.add(CH,-3,10,"S",recipe="thruster-fuel"); s.hub(-3,8,"N",only=["carbon"])
    s.add(CH,3,10,"S",recipe="thruster-oxidizer"); s.hub(3,8,"N",only=["iron-ore"])
    pipes(s,(-2,12),(2,12)); pipes(s,(-4,8),(-5,8),(-5,14),(-3,14)); pipes(s,(4,8),(5,8),(5,14),(2,14))
    s.add("thruster",0,16,"N")
    P=[(9,4),(9,7),(-10,4),(-10,7),(8,10),(8,13),(-8,10),(-8,13),(12,4),(12,7),(-13,4),(-13,7),(11,10),(-11,10),(11,13),(-11,13),(15,7),(-16,7)][:panels]
    for x,y in P: s.add("solar-panel",x,y)
    for p in ((-4,-5),(0,-5),(2,-5),(4,-4),(-5,-4),(4,2),(-5,2),(1,8),(-1,8),(6,9),(-6,9),(8,5+0) if False else (10,2),(-10,2) if True else None,(5,-5),(-6,-5)): s.pole(*p)
    s.save(); return s
if __name__=="__main__":
    s=swift("swift"); 
    from collections import Counter
    print(Counter(e.split()[2] for e in s.e))
