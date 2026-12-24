"""Gleba, a small works on the firm ground east of the jellynut grove (236..252,-251..-241) and the yumako soil (244..249,-219..-206):
two towers, one roboport over all of it, six biochambers, two boilers that burn jelly. Everything is carried by robots; what rots is thrown out and burnt."""
from gen import *
from s04 import A2
P="passive-provider-chest"; F="fast-inserter"; BC="biochamber"; ST="storage-chest"
def fresh():
    for f in (PF,WF): open(f,"w").write("[]")
def hand(l,*a,**k): return l.hand(*a,kind=F,**k)
def req(l,x,y,items):
    f=[{"comparator":"=","count":c,"index":i+1,"name":n,"quality":"normal"} for i,(n,c) in enumerate(items.items())]
    return l.add("requester-chest",x,y,request_filters={"sections":[{"filters":f,"index":1}],"trash_not_requested":True})
JT=(247,-246); YT=(250,-213); R0=-252
def camp():
    l=L("gleba_camp"); l.add("roboport",259,-231); l.add("cargo-landing-pad",267,-222,"N")
    for x in (262,263,264,265): l.add(ST,x,-229)
    for y in (-240,-243):
        l.add("boiler",BX,y,"E"); l.hand(261,y,"W",kind="burner-inserter"); req(l,260,y,{"jellynut":10,"spoilage":50,"solid-fuel":5})
        for x in (266,271): l.add("steam-engine",x,y,"E")
    l.add("offshore-pump",253,-240,"W"); pipes(l,(254,-240),(254,-238),(262,-238))
    l.req(255,-232,{"construction-robot":20}); hand(l,256,-232,"W")
    for p in ((261,-241),(256,-234),(261,-234),(265,-237),(272,-237),(262,-227),(256,-226),(255,-219),(257,-245),(259,-249)): l.pole(*p)
    l.save()
def towers():
    l=L("gleba_towers")
    for (x,y),s in ((JT,"jellynut"),(YT,"yumako")):
        l.add("agricultural-tower",x,y); req(l,x+3,y-1,{s+"-seed":10}); hand(l,x+2,y-1,"E"); hand(l,x+2,y+1,"W"); l.add(P,x+3,y+1); l.pole(x+3,y)
    l.save()
def works():
    l=L("gleba_works")
    rows=[("pentapod-egg",{"nutrients":60,"pentapod-egg":1},("pentapod-egg",8)),("agricultural-science-pack",{"bioflux":4,"pentapod-egg":3,"nutrients":10},("agricultural-science-pack",2000)),
          ("nutrients-from-bioflux",{"bioflux":15,"nutrients":10},("nutrients",150)),("bioflux",{"yumako-mash":45,"jelly":36,"nutrients":10},("bioflux",150)),
          ("yumako-processing",{"yumako":20,"nutrients":10},("yumako-mash",150)),("jellynut-processing",{"jellynut":20,"nutrients":10},("jelly",150))]
    for i,(r,it,lim) in enumerate(rows):
        x=258+4*i; l.add(BC,x,R0,"N",recipe=r); req(l,x-1,R0+3,it); hand(l,x-1,R0+2,"S"); hand(l,x+1,R0+2,"N",limit=lim); l.add(P,x+1,R0+3); l.pole(x+2,R0+2)
    l.add("offshore-pump",255,R0-2,"W"); pipes(l,(256,R0-2),(257,R0-2))
    # the start and every restart: nutrients out of spoilage; and the maker of the chambers themselves
    for i,(r,it,lim) in enumerate((("nutrients-from-spoilage",{"spoilage":50},("nutrients",15)),("biochamber",{"iron-plate":20,"electronic-circuit":5,"nutrients":5,"pentapod-egg":1,"landfill":1},("biochamber",1)))):
        x=277; y=-243+5*i; l.add(A2,x,y,recipe=r); req(l,x+3,y-1,it); hand(l,x+2,y-1,"E"); hand(l,x+2,y+1,"W",limit=lim); l.add(P,x+3,y+1); l.pole(x+3,y)
    l.save()
def guard():
    l=L("gleba_guard")
    for x,y in ((243,-258),(256,-257),(270,-257),(283,-250),(284,-238),(242,-238),(240,-222),(240,-210),(256,-205),(262,-214)): l.add("gun-turret",x,y,"N")
    l.raw()
def silo():
    l=L("gleba_silo"); x,y=279,-228; l.add("rocket-silo",x,y,"N",recipe="rocket-part")
    for i,(n,k) in enumerate((("processing-unit",50),("low-density-structure",50),("rocket-fuel",50))): req(l,x-1+i,y+6,{n:k}); hand(l,x-1+i,y+5,"S")
    l.pole(x+2,y+5); l.pole(273,-223); l.pole(267,-228)
    l.save()
BX=262
if __name__=="__main__":
    import shutil
    for f in (PF,WF): shutil.copy(f,f+".keep")
    fresh(); camp(); towers(); works(); guard(); silo()
    for f in (PF,WF): os.replace(f+".keep",f)
