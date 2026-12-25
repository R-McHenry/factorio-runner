"""Swift: a ship without belts. Every turret, crusher and fuel plant is served by a hand from the hub itself (hands cannot take from
cargo bays on a platform: measured on the bench). Hub cells -4..3 both ways. Flies north, one thruster."""
from gen import *
from s04 import A2
CHUNK={"iron":"metallic-asteroid-chunk","coal":"carbonic-asteroid-chunk","ice":"oxide-asteroid-chunk"}
CR={"iron":("metallic-asteroid-crushing","iron-ore"),"coal":("carbonic-asteroid-crushing","carbon"),"ice":("oxide-asteroid-crushing","ice")}
PANELS=[(6,6),(9,3),(9,6),(-7,6),(-10,3),(-10,6),(6,10),(9,10),(-7,10),(-10,10),(12,3),(12,6),(-13,3),(-13,6),(12,9),(-13,9)]
def swift(name,panels=10,mag="firearm-magazine",keep=200,rounds=400):
    s=Ship(name); CH="chemical-plant"
    def crush(k,hin,din,hout,dout,at,d):
        s.add("crusher",*at,d,recipe=CR[k][0]); s.hub(*hin,din,only=[CHUNK[k]],when=(CR[k][1],"<",keep)); s.hub(*hout,dout)
    # north: three turrets and the ice crusher
    for x in (-3,1,3): s.hub(x,-5,"S",only=[mag],kind="fast-inserter"); s.add("gun-turret",x,-6,"N")
    crush("ice",(-2,-5),"S",(-1,-5),"N",(-1,-7),"N")
    for hx,d,back,tx,cx,k in ((4,"W","E",6,6,"iron"),(-5,"E","W",-6,-7,"coal")):
        s.hub(hx,-4,d,only=[mag],kind="fast-inserter"); s.add("gun-turret",tx,-4,"N")
        s.collector(cx,-2,back,CHUNK.values())
        for y,c in ((-3,k),(-2,"ice")): s.hub(hx,y,back,only=[CHUNK[c]],when=(CHUNK[c],"<",15))
        crush(k,(hx,0),d,(hx,1),back,(cx,1),"E")
    # power for the hands down both flanks comes from poles on the free cells of the hub's edge
    s.add("electric-furnace",-7,3); s.hub(-5,2,"E",only=["iron-ore"],when=("iron-plate","<",keep)); s.hub(-5,3,"W")
    s.add(A2,6,3,recipe=mag); s.hub(4,2,"W",only=["iron-plate"],when=(mag,"<",rounds)); s.hub(4,3,"E")
    # fuel: long hands reach over a row that carries the ice plant's water to its neighbours and leaves room for poles; one thruster under them
    LG="long-handed-inserter"
    s.add(CH,-1,7,"S",recipe="ice-melting"); s.hub(-1,4,"N",only=["ice"],kind=LG)
    s.add(CH,-4,7,"N",recipe="thruster-fuel"); s.hub(-4,4,"N",only=["carbon"],kind=LG)
    s.add(CH,2,7,"N",recipe="thruster-oxidizer"); s.hub(2,4,"N",only=["iron-ore"],kind=LG)
    for c in ((-3,5),(-2,5),(0,5),(1,5),(-3,9),(3,9),(2,9)): pipes(s,c,c)
    s.add("thruster",0,11,"N")
    for x,y in PANELS[:panels]: s.add("solar-panel",x,y)
    for p in ((-4,-5),(0,-5),(2,-5),(4,-5),(-5,-5),(4,-1),(-5,-1),(3,4),(0,4),(-5,4),(4,4),(8,1),(-9,1),(4,9),(-5,9),(8,8),(-9,8)): s.pole(*p)
    s.save(); return s
if __name__=="__main__":
    s=swift("swift"); print(s.coll_line("swift"))
