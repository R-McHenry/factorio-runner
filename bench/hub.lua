-- bench only: the hub's stock by script
local h = game.surfaces[ARGS.kv.surface].find_entities_filtered{name = "space-platform-hub"}[1]
local inv = h.get_inventory(defines.inventory.hub_main)
for n, c in pairs{["space-platform-foundation"]=200, ["solar-panel"]=8, ["asteroid-collector"]=3, crusher=3, ["electric-furnace"]=1, ["assembling-machine-2"]=1, inserter=20, ["medium-electric-pole"]=10} do inv.insert{name=n, count=c} end
rcon.print("filled")
