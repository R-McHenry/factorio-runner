"""The quality workshop on Fulgora: two wheels fed only with what the scrap recyclers gave better than normal.
U (uncommon): green circuits, quality modules, second quality modules, recyclers. R (rare): green circuits handed on to quality modules."""
from gen import *
import json
A2="assembling-machine-2"; P="passive-provider-chest"; F="fast-inserter"
if __name__=="__main__":
    json.dump([(-28,-94,"medium-electric-pole")],open(PF,"w")); json.dump([],open(WF,"w"))
    r=lambda n,q:f"{n}:{q}"
    l=L("fq_uncommon"); l.pole(-31,-92)
    u="uncommon"
    wheel(l,-35,-90,{f"{n}@{u}":c for n,c in (("iron-plate",10),("copper-cable",30),("electronic-circuit",20),("advanced-circuit",20),("processing-unit",12),("quality-module",8),("steel-plate",40),("iron-gear-wheel",80),("concrete",40))},
        {"N":(A2,r("electronic-circuit",u)),"E":(A2,r("quality-module",u)),"S":(A2,r("quality-module-2",u)),"W":(A2,r("recycler",u))},chest=P,feed=F,
        out={"Nb":(f"electronic-circuit@{u}",100),"Ea":(f"quality-module@{u}",60),"Sa":(f"quality-module-2@{u}",60),"Wb":(f"recycler@{u}",19)}); l.save()
    # (their output hands are pasted as fast inserters: no plain ones lie on Fulgora; done with sed in out/)
    l=L("fq_rare"); u="rare"; l.pole(-39,-86)
    wheel(l,-44,-83,{f"{n}@{u}":c for n,c in (("iron-plate",10),("copper-cable",30),("electronic-circuit",20),("advanced-circuit",20))},
        {"N":(A2,r("electronic-circuit",u)),"E":(A2,r("quality-module",u))},chest=P,feed=F,give=("NE",),out={"Ea":(f"quality-module@{u}",60)}); l.save()
