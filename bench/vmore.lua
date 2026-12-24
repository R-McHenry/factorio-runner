-- bench only: what a second load of the ship would bring
for _,p in pairs(game.forces.player.platforms) do for n,c in pairs{carbon=800,["refined-concrete"]=100,["steel-plate"]=200,["sulfuric-acid-barrel"]=60,["lubricant-barrel"]=4,["electronic-circuit"]=150} do p.hub.insert{name=n,count=c} end end rcon.print("ok")
