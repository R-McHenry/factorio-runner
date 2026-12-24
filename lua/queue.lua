-- A player's hand on the research list: the first seven of a wanted list that can be begun; military ones only while their packs are there.
--   queue.lua to=a,b,c [mil=20]     (each goal's own forerunners are put before it)
local F,s=game.forces.player,game.surfaces.nauvis local T=F.technologies
local function left(p) local st=F.get_item_production_statistics(s) return st.get_input_count(p)-st.get_output_count(p) end
local have={} for _,p in pairs{"military-science-pack","chemical-science-pack","utility-science-pack","production-science-pack","space-science-pack"} do have[p]=left(p) end
local q,inq={},{}
local function ok(t) for _,i in pairs(t.research_unit_ingredients) do if have[i.name] and have[i.name]<(i.name=="military-science-pack" and tonumber(ARGS.kv.mil or 20) or 5) then return false end end return true end
local function put(n) local t=T[n] if not t then return false end if t.researched or inq[n] then return true end if t.prototype.research_trigger or not t.enabled then return false end
  for k in pairs(t.prerequisites) do if not put(k) then return false end end
  if #q>=7 or not ok(t) then return false end q[#q+1]=n inq[n]=true return true end
for n in ARGS.kv.to:gmatch("[^,]+") do put(n) end
local now={} for _,t in pairs(F.research_queue) do now[#now+1]=t.name end
if #q>0 and table.concat(q,",")~=table.concat(now,",") then F.research_queue=q end
rcon.print("Q "..table.concat(q," ").." | packs left mil "..have["military-science-pack"].." blue "..have["chemical-science-pack"])
