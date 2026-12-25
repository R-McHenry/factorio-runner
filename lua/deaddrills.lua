-- drills on dug-out ground ordered up
local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='mining-drill',force='player'}) do if e.status==defines.entity_status.no_minable_resources and e.name=='electric-mining-drill' then e.order_deconstruction(game.forces.player) n=n+1 end end rcon.print(n..' ordered up')
