-- BENCH ONLY: Ember with everything for its engines, free, over Fulgora; the run's own level of research
local f=game.forces.player f.unlock_space_platforms()
for _,t in pairs{'physical-projectile-damage-2','weapon-shooting-speed-2','space-science-pack','automation-2','gun-turret','space-platform-thruster','planet-discovery-vulcanus'} do f.technologies[t].research_recursive() end
local p=f.create_space_platform{name='ember',planet='fulgora',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
local h=p.hub.get_inventory(defines.inventory.hub_main)
for k,n in pairs{['space-platform-foundation']=350,crusher=1,['asteroid-collector']=4,['assembling-machine-2']=4,inserter=24,['long-handed-inserter']=2,['solar-panel']=13,['medium-electric-pole']=14,['gun-turret']=4,['firearm-magazine']=1200,['iron-plate']=600,ice=500,['iron-ore']=300,pipe=40,pump=1,["chemical-plant"]=3,thruster=1} do local g=h.insert{name=k,count=n} if g<n then rcon.print('short '..k..g) end end
