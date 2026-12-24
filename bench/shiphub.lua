-- bench only: the hub's stock by script
local h = game.surfaces[ARGS.kv.surface].find_entities_filtered{name = "space-platform-hub"}[1]
local inv = h.get_inventory(defines.inventory.hub_main)
for n, c in pairs{["space-platform-foundation"]=500, ["solar-panel"]=12, ["asteroid-collector"]=4, crusher=4, ["electric-furnace"]=1, ["assembling-machine-2"]=1, ["chemical-plant"]=3, ["gun-turret"]=10, thruster=2, ["cargo-bay"]=2, ["storage-tank"]=2, pipe=60, ["pipe-to-ground"]=6, inserter=24, ["medium-electric-pole"]=14, ["firearm-magazine"]=1000} do inv.insert{name=n, count=c} end
rcon.print("filled")
