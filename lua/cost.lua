-- the open and next technologies: cost, packs, what they wait on
for n, t in pairs(game.forces.player.technologies) do if not t.researched and t.enabled then
  local p = {} for _, i in pairs(t.research_unit_ingredients) do p[#p+1] = i.name:sub(1,4) end local q = {} for k, r in pairs(t.prerequisites) do if not r.researched then q[#q+1] = k end end
  local tr = t.prototype.research_trigger local only = true for _, i in pairs(t.research_unit_ingredients) do if not ({["automation-science-pack"]=1,["logistic-science-pack"]=1,["chemical-science-pack"]=1,["military-science-pack"]=1,["space-science-pack"]=1})[i.name] then only = false end end
  if only then rcon.print(n.." "..(tr and ("TRIGGER "..tr.type.." "..tostring(tr.item and (tr.item.name or tr.item) or tr.entity and (tr.entity.name or tr.entity) or "")) or t.research_unit_count.."x"..table.concat(p,"+")).." wait: "..table.concat(q," ")) end end end
