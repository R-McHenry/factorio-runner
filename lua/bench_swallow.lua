-- BENCH ONLY: a free platform over Fulgora with a whole ship's parts; the run's own level of research
local f=game.forces.player f.unlock_space_platforms()
for _,t in pairs{'physical-projectile-damage-2','weapon-shooting-speed-2','space-science-pack','automation-2','gun-turret','space-platform-thruster','electric-energy-distribution-2','advanced-material-processing-2','planet-discovery-vulcanus','advanced-asteroid-processing'} do local T=f.technologies[t] if T and t~='advanced-asteroid-processing' then T.research_recursive() end end
local p=f.create_space_platform{name='swallow',planet='fulgora',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
local h=p.hub.get_inventory(defines.inventory.hub_main)
for k,n in pairs{['space-platform-foundation']=950,['transport-belt']=112,pipe=43,inserter=18,['solar-panel']=18,['medium-electric-pole']=18,['fast-inserter']=16,['gun-turret']=16,['pipe-to-ground']=12,['long-handed-inserter']=7,['cargo-bay']=5,['underground-belt']=4,['chemical-plant']=4,['asteroid-collector']=3,crusher=3,['electric-furnace']=2,thruster=2,substation=1,['assembling-machine-2']=1,['firearm-magazine']=700,ice=50} do local k2=h.insert{name=k,count=n} if k2<n then rcon.print('short '..k..' '..k2) end end
rcon.print(p.surface.name)
