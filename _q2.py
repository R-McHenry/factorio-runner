from s22_walls import *
r=Run(log=False); laser_post(r,104,44,port=True)
print(r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='logistic-container',force='player'}) do if not e.logistic_network then o[#o+1]=e.name..' '..e.position.x..','..e.position.y..' '..(e.get_inventory(1).get_contents()[1] and e.get_inventory(1).get_contents()[1].name..'='..e.get_inventory(1).get_contents()[1].count or '') end end return o"))
