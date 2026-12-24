-- the techs still to do before a goal, in order, with their cost.  road.lua to=rocket-silo,laser-turret
local F=game.forces.player local seen,o,tot={},{},{}
local function go(n) if seen[n] then return end seen[n]=true local t=F.technologies[n] if t.researched then return end for k in pairs(t.prerequisites) do go(k) end
 local c={} for _,i in pairs(t.research_unit_ingredients) do c[#c+1]=i.name:gsub("%-science%-pack",""):sub(1,8) tot[i.name]=(tot[i.name] or 0)+i.amount*t.research_unit_count end
 local tr=t.prototype.research_trigger o[#o+1]=n.." "..(tr and ("TRIGGER "..serpent.line(tr)) or (t.research_unit_count.."x["..table.concat(c,",").."] "..t.research_unit_energy/60 .."s")) end
for n in ARGS.kv.to:gmatch("[^,]+") do o[#o+1]="-- "..n go(n) end rcon.print(table.concat(o,"\n").."\ntotal "..serpent.line(tot))
