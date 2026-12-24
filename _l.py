from s18_oil import *
r=Run(log=False); r.load("s18d"); print(r.clock(), r.stock("uranium-fuel-cell"), r.stock("boiler"), r.stock("steam-engine"), r.stock("steam-turbine"), r.stock("solar-panel"), r.stock("offshore-pump"), r.stock("heat-exchanger"), r.stock("accumulator"), Spider(r).hp()); print(r.lua(open("lab/power.lua").read())[-900:]); print(r.lua(open("lab/coal.lua").read())[-1500:])
r.go(3*MIN); print(r.lua(open("lab/power.lua").read())[-500:]); print(power.state(r))
