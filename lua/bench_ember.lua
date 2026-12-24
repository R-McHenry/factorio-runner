-- BENCH ONLY: a free platform over Fulgora with what Ember needs in its hub; the damage research of the run's own level
local f=game.forces.player f.unlock_space_platforms()
for _,t in pairs{'physical-projectile-damage-1','weapon-shooting-speed-1','physical-projectile-damage-2','weapon-shooting-speed-2','space-science-pack','automation-2','military-2','gun-turret'} do f.technologies[t].research_recursive() end
local p=f.create_space_platform{name='ember',planet='fulgora',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
local h=p.hub.get_inventory(defines.inventory.hub_main)
for k,n in pairs{['space-platform-foundation']=250,crusher=1,['asteroid-collector']=4,['assembling-machine-2']=3,inserter=22,['solar-panel']=11,['medium-electric-pole']=13,['gun-turret']=4,['piercing-rounds-magazine']=1000,['iron-plate']=1000,ice=500} do h.insert{name=k,count=n} end
rcon.print(p.surface.name..' '..serpent.line(p.hub.position)) for _,k in pairs{'piercing-rounds-magazine','firearm-magazine','iron-plate','ice'} do rcon.print(k..' '..prototypes.item[k].weight/1000) end
local a=prototypes.entity['medium-metallic-asteroid'] rcon.print(a.get_max_health()..serpent.line(a.resistances)) rcon.print(serpent.line(p.surface.global_effect))
