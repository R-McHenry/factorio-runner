-- the research queue kept to what the packs in stock can pay for: first=a,b,c are taken first when they can be paid; else the cheapest open one.  Never an agricultural, cryogenic or promethium one
local f=game.forces.player local net=game.surfaces.nauvis.find_logistic_network_by_position({30,-3},'player') local stock={}
local function have(n) if not stock[n] then stock[n]=net.get_item_count(n) end return stock[n] end
local small={['automation-science-pack']=8,['logistic-science-pack']=8}
local function can(t) if t.prototype.research_trigger or t.researched or not t.enabled then return false end for _,p in pairs(t.prerequisites) do if not p.researched then return false end end
 for _,i in pairs(t.research_unit_ingredients) do if have(i.name)<(small[i.name] or 40) then return false end end return true end
local first={} for n in (ARGS.kv.first or ''):gmatch('[^,]+') do first[#first+1]=n end
local L={} for k,n in ipairs(first) do local t=f.technologies[n] if t and can(t) then L[#L+1]={n,-100000+k} end end
for n,t in pairs(f.technologies) do if can(t) then L[#L+1]={n,t.research_unit_count*(t.research_unit_energy/60+10)*(#t.research_unit_ingredients)} end end
table.sort(L,function(a,b) return a[2]<b[2] end)
local cur=f.current_research if cur and can(cur) and not ARGS.kv.now then rcon.print('goes on with '..cur.name..' '..math.floor(f.research_progress*100)..'%') return end
if #L==0 then rcon.print('nothing payable') return end
f.cancel_current_research() while f.current_research do f.cancel_current_research() end local q,o={},{} for _,x in ipairs(L) do if not q[x[1]] and #o<6 then q[x[1]]=true if f.add_research(x[1]) then o[#o+1]=x[1] end end end
rcon.print('queue: '..table.concat(o,', '))
