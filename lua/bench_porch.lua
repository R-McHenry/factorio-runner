-- BENCH ONLY (free): the station whole on a free platform over Nauvis, everything researched that it needs
local f=game.forces.player
for _,t in pairs{'space-platform','space-science-pack','rocket-silo','electric-energy-accumulators','solar-energy','advanced-material-processing-2','automation-2'} do f.technologies[t].research_recursive() end
local p=f.create_space_platform{name='bench',planet='nauvis',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
p.hub.insert{name='space-platform-foundation',count=1500}
for _,i in pairs{'crusher','asteroid-collector','solar-panel','inserter','medium-electric-pole','electric-furnace','assembling-machine-2'} do p.hub.insert{name=i,count=30} end
rcon.print(p.surface.name)
