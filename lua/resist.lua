local o={}
for _,k in ipairs{"small-metallic-asteroid","medium-metallic-asteroid","medium-oxide-asteroid","medium-carbonic-asteroid","big-metallic-asteroid"} do local p=prototypes.entity[k]; o[#o+1]=k.." hp "..p.get_max_health().." "..helpers.table_to_json(p.resistances or {}) end
local f=game.forces.player
o[#o+1]="bullet dmg "..f.get_ammo_damage_modifier("bullet").." turret "..f.get_turret_attack_modifier("gun-turret").." speed "..f.get_gun_speed_modifier("bullet")
for _,t in ipairs{"military-science-pack","military-2","military","physical-projectile-damage-3","weapon-shooting-speed-3","stone-wall","rocketry"} do o[#o+1]=t.." "..tostring(f.technologies[t].researched) end
for _,n in ipairs{"firearm-magazine","piercing-rounds-magazine","military-science-pack","grenade","space-platform-starter-pack"} do o[#o+1]=n.." "..helpers.table_to_json(prototypes.recipe[n].ingredients).." -> "..prototypes.recipe[n].products[1].amount end
for _,p in pairs(f.platforms) do o[#o+1]=p.name.." idx "..p.index end
rcon.print(table.concat(o,"\n"))
