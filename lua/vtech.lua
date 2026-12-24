-- what the labs could still study: ARGS pack=NAME (only techs using it), with their packs and whether they are open now
local f=game.forces.player for n,t in pairs(f.technologies) do if not t.researched and t.enabled then local o,has={},false for _,i in pairs(t.research_unit_ingredients) do o[#o+1]=i.name:gsub('%-science%-pack','') if i.name==ARGS.kv.pack then has=true end end
 local ok=true for _,p in pairs(t.prerequisites) do if not p.researched then ok=false end end local tr=t.prototype.research_trigger
 if (has or (tr and ok)) then rcon.print(n..' '..(ok and 'OPEN' or 'later')..' '..t.research_unit_count..'x '..table.concat(o,'+')..(tr and ' trigger '..serpent.line(tr) or '')) end end end
