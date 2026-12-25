"""Home's quality line (66 h): uncommon recyclers sift surplus iron and copper plates, a wheel makes gears and gun turrets of what comes out better."""
from gen import *
import json
A2="assembling-machine-2"; P="passive-provider-chest"; F="fast-inserter"
if __name__=="__main__":
    json.dump([(90,12,"big-electric-pole")],open(PF,"w")); json.dump([],open(WF,"w"))
    l=L("hq_wheel")
    wheel(l,80,12,{"iron-plate@uncommon":100,"copper-plate@uncommon":20,"iron-plate@rare":100,"copper-plate@rare":20},
        {"N":(A2,"iron-gear-wheel"),"E":(A2,"gun-turret"),"S":(A2,"iron-gear-wheel"),"W":(A2,"gun-turret")},chest=P,feed=F,give=("NE","SW"),
        out={"Ea":("gun-turret@uncommon",100),"Wb":("gun-turret@rare",100)})
    for x,y in ((86,12),(75,9),(70,9),(66,9)): l.pole(x,y)
    l.save()
    p=H+"/out/hq_wheel.fkp"; t=open(p).read().replace(" inserter "," fast-inserter "); open(p,"w").write(t)
