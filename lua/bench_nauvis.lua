-- BENCH ONLY: revives the ghosts on Nauvis, gives robots and the bill of the rest in free chests
local s=game.surfaces.nauvis local f=game.forces.player
for _,t in pairs{'physical-projectile-damage-2','weapon-shooting-speed-2','space-science-pack','automation-2','gun-turret','military-2','stone-wall','logistic-system','advanced-material-processing-2','military-science-pack','utility-science-pack'} do if f.technologies[t] then f.technologies[t].research_recursive() end end
for i=1,3 do for _,g in pairs(s.find_entities_filtered{name='entity-ghost'}) do g.revive() end end
for _,r in pairs(s.find_entities_filtered{name='roboport'}) do r.insert{name='logistic-robot',count=50} r.insert{name='construction-robot',count=50} end
local bill=helpers.json_to_table(ARGS.kv.bill) local c=s.find_entities_filtered{name='storage-chest'} local i=0
for k,n in pairs(bill) do i=i%#c+1 c[i].insert{name=k,count=n} end
for _,k in pairs{'automation-science-pack','logistic-science-pack','chemical-science-pack','space-science-pack','utility-science-pack'} do c[1].insert{name=k,count=200} end c[2].insert{name='firearm-magazine',count=200} c[3].insert{name='coal',count=150}
rcon.print(s.count_entities_filtered{force='player'}..' pieces')
