from s16_space import *
import works
works.town_now.__defaults__[0][0]=True
r=Run(log=False); S=town1_now(); print(lost(r,S), clashes(S)); print(r.clock(), r.ghosts()); print(r.lua(open("lab/guns.lua").read()))
