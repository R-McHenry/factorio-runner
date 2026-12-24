"""Stage 9: requester chests at last (logistic-system), and with them a street of wheels to the east: military, production and utility packs,
modules (quality among them), more blue, more red circuits, low density structure, labs."""
from gen import *
from s04 import A2
P="passive-provider-chest"; F="fast-inserter"; CH="chemical-plant"
SITE={"mil":(48,26),"purple":(58,26),"yellow":(68,26),"mods":(78,26),"b2":(48,40),"b3":(58,40),"rc2":(68,40),"lds2":(78,40),"parts":(88,26),"lab2":(88,40)}
W={
 "mil":dict(req={"iron-plate":40,"copper-plate":10,"steel-plate":10,"coal":40,"stone-wall":20},arms={"N":(A2,"firearm-magazine"),"E":(A2,"piercing-rounds-magazine"),"S":(A2,"military-science-pack"),"W":(A2,"grenade")},
    give=["NE","ES","WS"],out={"Sa":("military-science-pack",150),"Nb":("firearm-magazine",1000)}),
 "purple":dict(req={"iron-plate":30,"stone":40,"steel-plate":60,"advanced-circuit":10,"stone-brick":20,"productivity-module":4},arms={"N":(A2,"iron-stick"),"W":(A2,"rail"),"E":(A2,"electric-furnace"),"S":(A2,"production-science-pack")},
    give=["NW","WS","ES"],out={"Sa":("production-science-pack",150),"Ea":("electric-furnace",20)}),
 "yellow":dict(req={"processing-unit":8,"low-density-structure":12,"electronic-circuit":12,"steel-plate":10,"battery":10,"electric-engine-unit":6,"stone-brick":40,"flying-robot-frame":4},
    arms={"E":(A2,"flying-robot-frame"),"S":(A2,"utility-science-pack"),"N":(A2,"stone-wall")},give=["ES"],out={"Sa":("utility-science-pack",150),"Nb":("stone-wall",100),"Ea":("flying-robot-frame",30)}),
 "mods":dict(req={"electronic-circuit":40,"advanced-circuit":40},arms={"N":(A2,"speed-module"),"E":(A2,"productivity-module"),"S":(A2,"quality-module"),"W":(A2,"efficiency-module")},
    out={"Nb":("speed-module",20),"Ea":("productivity-module",40),"Sa":("quality-module",60),"Wb":("efficiency-module",20)}),
 "rc2":dict(req={"copper-plate":40,"electronic-circuit":40,"plastic-bar":40},arms={"N":(A2,"copper-cable"),"E":(A2,"advanced-circuit"),"S":(A2,"advanced-circuit"),"W":(A2,"advanced-circuit")},
    give=["NE","NW"],out={"Ea":("advanced-circuit",600),"Sa":("advanced-circuit",600),"Wb":("advanced-circuit",600)}),
 "lds2":dict(req={"copper-plate":160,"steel-plate":20,"plastic-bar":40},arms={a:(A2,"low-density-structure") for a in "NESW"},
    out={k:("low-density-structure",400) for k in ("Ea","Sa","Wb","Nb")}),
 "parts":dict(req={"iron-plate":60,"copper-plate":40,"iron-gear-wheel":40,"electronic-circuit":40,"steel-plate":40,"copper-cable":40,"inserter":10},
    arms={"N":(A2,"iron-gear-wheel"),"E":(A2,"gun-turret"),"S":(A2,"space-platform-foundation"),"W":(A2,"fast-inserter")},give=["NE"],
    out={"Ea":("gun-turret",40),"Sa":("space-platform-foundation",300),"Wb":("fast-inserter",60)}),
}
W["b2"]=W["b3"]=dict(req={"iron-plate":20,"steel-plate":20,"iron-gear-wheel":20,"advanced-circuit":12,"sulfur":8},
    arms={"N":(A2,"pipe"),"E":(A2,"engine-unit"),"W":(A2,"engine-unit"),"S":(A2,"chemical-science-pack")},give=["NE","NW","ES","WS"],out={"Sa":("chemical-science-pack",200)})
PACKS=["automation","logistic","chemical","space","military","production","utility","agricultural","metallurgic","electromagnetic","cryogenic"]
if __name__=="__main__":
    l=L("east"); l.add("roboport",63,33)
    for x,y in ((45,20),(53,22),(53,30),(53,37),(60,33),(66,33),(73,33),(83,33)): l.pole(x,y)
    l.save()
    for n,k in W.items():
        k=dict(k); req=k.pop("req"); l=L("w_"+n); wheel(l,*SITE[n],req,k.pop("arms"),chest=P,feed=F,**k); l.save()
    l=L("w_lab2"); cx,cy=SITE["lab2"]; wheel(l,cx,cy,{p+"-science-pack":10 for p in PACKS[:7]},{a:("lab",None) for a in "ESWN"},feed=F)
    for (x,y),(hx,hy),d in (((7,-1),(5,-1),"W"),((1,7),(1,5),"N"),((-1,-7),(-1,-5),"S")): l.add("lab",cx+x,cy+y); l.hand(cx+hx,cy+hy,d); 
    l.pole(cx+5,cy+1); l.pole(cx+3,cy+5); l.pole(cx-3,cy-5); l.save()
    print({n:len([e for e in open(f"{H}/out/w_{n}.fkp") if e.startswith("e ")]) for n in SITE})
