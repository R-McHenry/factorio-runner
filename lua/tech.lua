local f=game.forces.player; local d,a={}, {}
for n,t in pairs(f.technologies) do if t.researched then d[#d+1]=n elseif t.enabled then local ok=true for _,p in pairs(t.prerequisites) do if not p.researched then ok=false end end if ok then local s="" for _,i in pairs(t.research_unit_ingredients) do s=s..i.name:sub(1,3).."," end a[#a+1]=n.."("..t.research_unit_count.."x"..(t.research_unit_energy/60).." "..s..")" end end end
rcon.print("DONE "..table.concat(d," ").."\nOPEN "..table.concat(a," ").." TICK "..(game.tick/3600))
