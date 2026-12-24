from s21_fire import *
r=Run(log=False); r.decon(63,51,63,56,["transport-belt","entity-ghost"]); r.go(20*SEC); r.lay(power.solid_branch(),"solid fuel for the smelters")
