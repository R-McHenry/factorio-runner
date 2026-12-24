-- technologies open now with the packs the base can make (red green blue white + any named), cheapest first
local f=game.forces.player local ok={["automation-science-pack"]=1,["logistic-science-pack"]=1,["chemical-science-pack"]=1,["space-science-pack"]=1}
for k in pairs((ARGS and ARGS.kv) or {}) do ok[k]=1 end
local o={}
for _,t in pairs(f.technologies) do if t.enabled and not t.researched then local pre=true for _,p in pairs(t.prerequisites) do if not p.researched then pre=false end end
 if pre then local can=true local s={} for _,i in pairs(t.research_unit_ingredients) do if not ok[i.name] then can=false end s[#s+1]=i.name:sub(1,3) end
  if t.prototype.research_trigger then o[#o+1]={0,"TRIGGER "..t.name} elseif can then o[#o+1]={t.research_unit_count,t.name.." "..t.research_unit_count.."x "..table.concat(s,",")} else o[#o+1]={1e9,"needs more: "..t.name.." "..table.concat(s,",")} end end end end
table.sort(o,function(a,b) return a[1]<b[1] end) local l={} for _,x in ipairs(o) do l[#l+1]=x[2] end rcon.print(table.concat(l,"\n"))
