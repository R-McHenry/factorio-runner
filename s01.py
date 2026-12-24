"""Stage 1: power, the first wheel (three machines) and a wheel of four furnaces that melts the kit's ore."""
from gen import *
base=[(8,11),(10,14),(14,14),(10,18),(14,18),(21,13),(21,17)]
# poles of the plant
P=[ln.split() for ln in open(H+"/out/plant.fkp") if "medium-electric-pole" in ln]
json.dump(sorted({(int(p[3].split(",")[0]),int(p[3].split(",")[1]),"medium-electric-pole") for p in P}),open(PF,"w"))
W=[ln.split() for ln in open(H+"/out/plant.fkp") if ln.startswith("w ")]; at={p[1]:tuple(map(int,p[3].split(","))) for p in P}
json.dump([(at[a[3]],at[a[4]]) for a in W if a[3] in at and a[4] in at],open(WF,"w"))
l=L("wA"); wheel(l,18,28,{"copper-plate":40,"iron-plate":60,"stone":30},
  {"N":("assembling-machine-1","copper-cable"),"E":("assembling-machine-1","electronic-circuit"),"S":("assembling-machine-1","stone-furnace")},
  give=["NE"],out={"Ea":("electronic-circuit",60),"Sa":None}); l.pole(15,22); l.save()
l=L("wF"); wheel(l,8,28,{"iron-ore":60,"copper-ore":40,"coal":20},{a:("stone-furnace",None) for a in "ESWN"},
  out={"Ea":None,"Sa":None,"Wb":None,"Nb":None},only={"E":["iron-ore","coal"],"S":["iron-ore","coal"],"W":["copper-ore","coal"],"N":["copper-ore","coal"]}); l.pole(9,23); l.save()
