from s19_power import *
from fk.game import write as W
r=Run(log=False); S=coal_drop(); print(clashes(S)); st=lambda: r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{119,33},{127,38}},to_be_deconstructed=true}) do n=n+1 end rcon.print(n)")=="0"
r.decon(121,34,122,36,["fast-inserter","inserter","steel-chest"]); r.decon(120,36,120,36,["inserter"]); r.decon(123,35,123,35,["fast-inserter"]); r.wait(st,"cleared",every=2*SEC,limit=5*MIN)
r.lay(S,"the fuel's own chest"); r.wait(lambda: not lost(r,S) and not bill_of_ghosts(r,105,33,130,42),"stands",every=3*SEC,limit=5*MIN); print(lost(r,S))
for x in W.carry(r.g,(120,35),"coal",200,"in",name="steel-chest").findings: print(x.msg)
r.go(90*SEC)
