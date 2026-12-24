from s16_space import *
r=Run(log=False); r.load("s16b"); print(r.clock(), r.lua(open("lab/_f.lua").read()))
