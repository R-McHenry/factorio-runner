-- where the end stands: study, silo bench, silo, pack, launches
local s,f=game.surfaces.nauvis,game.forces.player local o={string.format("%dh%02dm%02ds",math.floor(game.tick/216000),math.floor(game.tick/3600)%60,math.floor(game.tick/60)%60)}
o[#o+1]="study "..(f.current_research and f.current_research.name or "-").." "..math.floor(f.research_progress*100).."%"
for _,e in pairs(s.find_entities_filtered{name="rocket-silo"}) do o[#o+1]="silo parts "..e.rocket_parts.." status "..tostring(e.rocket_silo_status) end
o[#o+1]="launches "..f.rockets_launched
for _,p in pairs(f.platforms) do o[#o+1]="platform "..p.name.." hub "..tostring(p.hub~=nil) end
local st=f.get_item_production_statistics(s) for _,n in pairs{"processing-unit","low-density-structure","rocket-fuel","electric-engine-unit","concrete","rocket-silo","rocket-part","space-platform-foundation","space-platform-starter-pack","chemical-science-pack","steel-plate"} do o[#o+1]=n.." "..st.get_input_count(n) end
for _,c in pairs(s.find_entities_filtered{name="iron-chest",area={{28,-31},{58,-8}}}) do local t={} for _,i in pairs(c.get_inventory(1).get_contents()) do t[#t+1]=i.name.."="..i.count end o[#o+1]=c.position.x..","..c.position.y..": "..table.concat(t," ") end
rcon.print(table.concat(o,"\n"))
