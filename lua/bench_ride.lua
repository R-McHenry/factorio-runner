-- BENCH ONLY (free): the freighter whole over Nauvis, floor laid, her hold filled with ARGS trip's freight (out/cargo_fulgora.lua's lists written by make_ride.py), Fulgora known
local f=game.forces.player f.technologies['planet-discovery-fulgora'].researched=true
local p=f.create_space_platform{name='swallow',planet='nauvis',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
rcon.print(p.surface.name)
