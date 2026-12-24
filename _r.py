from s19_power import *
from fk.game import write as W
r=Run(log=False); r.decon(122,36,122,36,["inserter"])
print([f.msg for f in W.carry(r.g,(122,35),"coal",200,"in",name="steel-chest").findings])
