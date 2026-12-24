-- fills the research queue with what can be studied with the packs named (words: red green blue white black yellow purple), cheapest first; `only=name,name` puts those at the head
local P={red="automation-science-pack",green="logistic-science-pack",blue="chemical-science-pack",white="space-science-pack",black="military-science-pack",yellow="utility-science-pack",purple="production-science-pack"}
local f=game.forces.player local ok={}
-- a pack counts only once some lab holds it: a study that wants what nobody brings stops every lab
local held={} for _,l in pairs(game.surfaces.nauvis.find_entities_filtered{type="lab"}) do for _,i in pairs(l.get_inventory(defines.inventory.lab_input).get_contents()) do held[i.name]=(held[i.name] or 0)+i.count end end
for _,w in pairs(ARGS.words) do local n=P[w] or w if (held[n] or 0)>=8 then ok[n]=true end end
local known,q,c={}, {}, {}
for n,t in pairs(f.technologies) do known[n]=t.researched end
local function can(t) if t.researched or not t.enabled or t.prototype.research_trigger then return false end for _,i in pairs(t.research_unit_ingredients) do if not ok[i.name] then return false end end return true end
local function add(n) local t=f.technologies[n] if not t or known[n] or #q>=7 then return end if not can(t) then return end for _,p in pairs(t.prerequisites) do add(p.name) if not known[p.name] then return end end if #q<7 then q[#q+1]=n known[n]=true end end
for n in (ARGS.kv.only or ""):gmatch("[^,]+") do add(n) end
for n,t in pairs(f.technologies) do if can(t) then c[#c+1]={n,t.research_unit_count*t.research_unit_energy*(#t.research_unit_ingredients)} end end
table.sort(c,function(a,b) return a[2]<b[2] or a[2]==b[2] and a[1]<b[1] end) for _,x in ipairs(c) do add(x[1]) end
f.research_queue=q local o={} for _,t in pairs(f.research_queue) do o[#o+1]=t.name end rcon.print("studies: "..table.concat(o," "))
