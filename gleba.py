"""Gleba, a small works on the firm ground at (-58..-30,-322..-298), between the yumako soil (-85..-60,-392..-370: 7 whole plots) and the jellynut
grove (-20..5,-255..-230: 16 whole plots); a plot counts only when the tree's whole box lies on the soil. (First tried at (262,-232): no whole yumako plot there.)
The coordinates in camp/works are those of the first place; D moves them. Two towers, four roboports, six biochambers, two boilers that burn jelly. Everything is carried by robots; what rots is thrown out and burnt."""
from gen import *
from s04 import A2
P="passive-provider-chest"; F="fast-inserter"; BC="biochamber"; ST="storage-chest"
def fresh():
    for f in (PF,WF): open(f,"w").write("[]")
def hand(l,*a,**k): return l.hand(*a,kind=F,**k)
def req(l,x,y,items):
    f=[{"comparator":"=","count":c,"index":i+1,"name":n,"quality":"normal"} for i,(n,c) in enumerate(items.items())]
    return l.add("requester-chest",x,y,request_filters={"sections":[{"filters":f,"index":1}],"trash_not_requested":True})
JT=(-10,-243); YT=(-72,-381); R0=-252
D=(-314,-66)
class G(L):
    def __init__(s,n,d=D): super().__init__(n); s.d=d
    def add(s,n,x,y,d="",**kw): return super().add(n,x+s.d[0],y+s.d[1],d,**kw)
    def save(s): s.d=(0,0); super().save()
def far():
    l=L("gleba_far")
    for x,y in ((-62,-344),(-66,-368),(-25,-262)): l.add("roboport",x,y)
    for x,y in ((-60,-323),(-60,-341),(-64,-364),(-41,-286),(-28,-265)): l.pole(x,y,"big-electric-pole")
    for x,y in ((-60,-316),(-64,-372),(-66,-377),(-44,-293),(-23,-260),(-19,-253),(-14,-247)): l.pole(x,y)
    l.save()
def camp():
    l=G("gleba_camp"); l.add("roboport",259,-231); l.add("cargo-landing-pad",267,-222,"N")
    for x in (262,263,264,265): l.add(ST,x,-229)
    for y in (-240,-243):
        l.add("boiler",BX,y,"E"); l.hand(261,y,"W",kind="burner-inserter"); req(l,260,y,{"jelly":100,"yumako-mash":100,"solid-fuel":50}); req(l,260,y+1,{"spoilage":20}); k=l.hand(261,y+1,"W",kind="burner-inserter",connect_to_logistic_network="true",logistic_condition=cond("spoilage",">",800))
        for x in (266,271): l.add("steam-engine",x,y,"E")
    l.add("offshore-pump",253,-240,"W"); pipes(l,(254,-240),(254,-238),(262,-238))
    l.req(255,-232,{"construction-robot":20,"logistic-robot":40}); hand(l,256,-232,"W")
    for p in ((261,-241),(256,-234),(261,-234),(265,-237),(272,-237),(262,-227),(256,-226),(255,-219),(253,-237),(257,-245),(259,-249)): l.pole(*p)
    l.save()
def towers():
    l=L("gleba_towers")
    for (x,y),s in ((JT,"jellynut"),(YT,"yumako")):
        l.add("agricultural-tower",x,y); req(l,x+3,y-1,{s+"-seed":10}); hand(l,x+2,y-1,"E"); hand(l,x+2,y+1,"W"); l.add(P,x+3,y+1); l.pole(x+3,y)
    l.save()
def works():
    """gleba_works: what makes nutrients out of fruit; gleba_eggs: the breeder and the pack maker, laid only when bioflux flows (they would eat the first nutrients)"""
    l=G("gleba_works"); lw=l; le=G("gleba_eggs"); lp=G("gleba_packs")
    rows=[("pentapod-egg",{"nutrients":40,"pentapod-egg":2},("pentapod-egg",6)),("agricultural-science-pack",{"bioflux":4,"pentapod-egg":3,"nutrients":10},("agricultural-science-pack",2000)),
          ("nutrients-from-bioflux",{"bioflux":15,"nutrients":10},("nutrients",150)),("bioflux",{"yumako-mash":45,"jelly":36,"nutrients":10},("bioflux",150)),
          ("yumako-processing",{"yumako":60,"nutrients":10},("yumako-mash",400)),("jellynut-processing",{"jellynut":60,"nutrients":10},("jelly",400))]
    for i,(r,it,lim) in enumerate(rows):
        l=le if i<1 else lp if i<2 else lw; x=258+4*i; l.add(BC,x,R0,"N",recipe=r); req(l,x-1,R0+3,it); hand(l,x-1,R0+2,"S"); hand(l,x+1,R0+2,"N",limit=lim); l.add(P,x+1,R0+3); l.pole(x+2,R0+2)
    l=le
    # the breeder's eggs go first back to its own chest; what is over is trashed from there to the net (else the pack maker eats the last egg)
    l.hand(258,R0+3,"E",kind=F,only=["pentapod-egg"])
    l.add("offshore-pump",254,R0+5,"W"); pipes(l,(255,R0+5),(255,R0-2),(257,R0-2)); l=lw
    # the start and every restart: nutrients out of spoilage; and the maker of the chambers themselves
    for i,(r,it,lim) in enumerate((("nutrients-from-spoilage",{"spoilage":100},("nutrients",60)),("biochamber",{"iron-plate":20,"electronic-circuit":5,"nutrients":5,"pentapod-egg":1,"landfill":1},("biochamber",2)))):
        x=277; y=-243+5*i; l.add(A2,x,y,recipe=r); req(l,x+3,y-1,it); hand(l,x+2,y-1,"E"); hand(l,x+2,y+1,"W",limit=lim); l.add(P,x+3,y+1); l.pole(x+3,y)
    l.save(); le.save(); lp.save()
def guard():
    l=L("gleba_guard")
    for x,y in ((-66,-322),(-52,-326),(-36,-326),(-20,-312),(-16,-296),(-30,-284),(-66,-300),(-66,-284),(-50,-280),(-70,-312),(-70,-306),(-70,-294),(-60,-326),(-44,-326),(-64,-332),(-56,-332),(-66,-348),(-57,-346)): l.add("gun-turret",x,y,"N")
    l.raw()
def guard2():
    """laid when the nests are gone: round the towers and the far ports"""
    l=L("gleba_guard2")
    for x,y in ((-82,-392),(-66,-394),(-84,-376),(-82,-364),(-56,-388),(-54,-364),(-72,-357),(-24,-250),(-2,-256),(2,-236),(-18,-230),(-72,-340),(-52,-344)): l.add("gun-turret",x,y,"N")
    l.raw()
def nest():
    """two strikes: fourteen turrets set by the spidertron's own robots some fifteen cells from a nest and loaded at once from its trunk; taken up again after"""
    for n,xs,ys in (("gleba_strike2",(-101,-98),range(-274,-249,4)),("gleba_strike1",(-88,-85),range(-372,-347,4))):
        l=L(n)
        for x in xs:
            for y in ys: l.add("gun-turret",x,y,"N")
        l.raw()
def silo():
    l=L("gleba_silo"); x,y=-25,-302; l.add("rocket-silo",x,y,"N",recipe="rocket-part")
    for i,(n,k) in enumerate((("processing-unit",50),("low-density-structure",50),("rocket-fuel",50))): req(l,x-1+i,y+6,{n:k}); hand(l,x-1+i,y+5,"S")
    l.pole(x+2,y+5); l.pole(-31,-297); l.pole(-39,-298)
    l.save()
BX=262
if __name__=="__main__":
    import shutil
    for f in (PF,WF): shutil.copy(f,f+".keep")
    fresh(); camp(); far(); towers(); works(); guard(); guard2(); nest(); silo()
    for f in (PF,WF): os.replace(f+".keep",f)
