-- one look: robots, power, enemies near, losses, turrets and rounds
local s,F=game.surfaces.nauvis,game.forces.player local o={}
o[#o+1]=("t %.1fmin evo %.3f poll %d"):format(game.tick/3600,game.forces.enemy.get_evolution_factor(s),s.get_total_pollution())
for _,n in pairs(F.logistic_networks.nauvis or {}) do o[#o+1]=("net cons %d/%d log %d/%d ports %d"):format(n.available_construction_robots,n.all_construction_robots,n.available_logistic_robots,n.all_logistic_robots,#n.cells) end
local t={0,0,0,1e9} for _,e in pairs(s.find_entities_filtered{name="gun-turret",force=F}) do local c=e.get_inventory(1).get_item_count() t[1]=t[1]+1 t[2]=t[2]+c if c==0 then t[3]=t[3]+1 end t[4]=math.min(t[4],c) end
o[#o+1]=("turrets %d rounds %d empty %d"):format(t[1],t[2],t[3])
local g={} for _,e in pairs(s.find_entities_filtered{name="entity-ghost",force=F}) do g[e.ghost_name]=(g[e.ghost_name] or 0)+1 end o[#o+1]="ghosts "..serpent.line(g)
local st=F.get_entity_build_count_statistics(s) local l={} for k,v in pairs(st.output_counts) do if type(k)=="string" then l[k]=v end end
local k=F.get_kill_count_statistics(s) local a,b={},{} for n,v in pairs(k.output_counts) do a[n]=v end for n,v in pairs(k.input_counts) do b[n]=v end
o[#o+1]="lost "..serpent.line(a) o[#o+1]="kills "..serpent.line(b)
local p=s.find_entities_filtered{type="electric-pole",limit=1}[1] if p then local n=p.electric_network_statistics if n then local w=0 for _,v in pairs(n.output_counts) do end end end
o[#o+1]="research "..(F.current_research and F.current_research.name.." "..math.floor(F.research_progress*100).."%" or "none")
local en=0 for _,e in pairs(s.find_entities_filtered{type="unit",force="enemy",area={{-110,-70},{140,130}}}) do en=en+1 end o[#o+1]="units in home box "..en
local n for _,w in pairs(F.logistic_networks.nauvis or {}) do if not n or #w.cells>#n.cells then n=w end end if n then local c={} for _,i in pairs(n.get_contents()) do c[#c+1]={i.count,i.name} end table.sort(c,function(x,y) return x[1]>y[1] end) local r={} for i=1,math.min(60,#c) do r[#r+1]=c[i][2].."="..c[i][1] end o[#o+1]="stock "..table.concat(r," ") end
rcon.print(table.concat(o,"\n"))
