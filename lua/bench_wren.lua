-- BENCH ONLY: Wren with everything she needs, free, over Fulgora; the run's own level of research
local f=game.forces.player f.unlock_space_platforms()
for _,t in pairs{'physical-projectile-damage-2','weapon-shooting-speed-2','space-science-pack','automation-2','gun-turret','space-platform-thruster','planet-discovery-vulcanus','repair-pack','advanced-material-processing-2'} do if f.technologies[t] then f.technologies[t].research_recursive() end end
local p=f.create_space_platform{name='wren',planet='fulgora',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
local h=p.hub.get_inventory(defines.inventory.hub_main)
for k,n in pairs{['space-platform-foundation']=600,crusher=3,['asteroid-collector']=4,['assembling-machine-2']=3,['electric-furnace']=3,accumulator=5,['fast-inserter']=6,inserter=34,['long-handed-inserter']=4,['solar-panel']=13,['medium-electric-pole']=32,['gun-turret']=16,['transport-belt']=30,splitter=1,['underground-belt']=2,['firearm-magazine']=300,['iron-plate']=1000,ice=600,['iron-ore']=100,pipe=60,pump=2,["chemical-plant"]=4,thruster=2,['repair-pack']=100} do local g=h.insert{name=k,count=n} if g<n then rcon.print('short '..k..g) end end
