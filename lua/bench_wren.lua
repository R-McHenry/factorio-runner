-- BENCH ONLY: Wren with everything she needs, free, over Fulgora; the run's own level of research
local f=game.forces.player f.unlock_space_platforms()
for _,t in pairs{'physical-projectile-damage-2','weapon-shooting-speed-2','space-science-pack','automation-2','gun-turret','space-platform-thruster','planet-discovery-vulcanus','repair-pack'} do if f.technologies[t] then f.technologies[t].research_recursive() end end
local p=f.create_space_platform{name='wren',planet='fulgora',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
local h=p.hub.get_inventory(defines.inventory.hub_main)
for k,n in pairs{['space-platform-foundation']=450,crusher=2,['asteroid-collector']=4,['assembling-machine-2']=3,inserter=30,['long-handed-inserter']=4,['solar-panel']=20,['medium-electric-pole']=30,['gun-turret']=12,['firearm-magazine']=300,['iron-plate']=2000,ice=600,['iron-ore']=200,pipe=60,pump=2,["chemical-plant"]=4,thruster=2,['repair-pack']=100} do local g=h.insert{name=k,count=n} if g<n then rcon.print('short '..k..g) end end
