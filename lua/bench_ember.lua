-- BENCH ONLY: a free platform over Fulgora with what Ember needs in its hub
local f=game.forces.player f.unlock_space_platforms() f.research_all_technologies()
local p=f.create_space_platform{name='ember',planet='fulgora',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
local h=p.hub.get_inventory(defines.inventory.hub_main)
for k,n in pairs{['space-platform-foundation']=400,crusher=1,['asteroid-collector']=4,['assembling-machine-2']=3,inserter=20,['solar-panel']=11,['medium-electric-pole']=13,['gun-turret']=4,['piercing-rounds-magazine']=200,['iron-plate']=1000,ice=500} do h.insert{name=k,count=n} end
rcon.print(p.surface.name..' '..serpent.line(p.hub.position))
