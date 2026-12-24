-- research.lua TECH ...: the force's queue is the first seven of these not known yet, in this order, their prerequisites before them
local f=game.forces.player local q,seen={},{}
-- what takes military packs waits until robots have brought the labs some
local mil=0 for _,l in pairs(game.surfaces.nauvis.find_entities_filtered{type='lab',force='player'}) do mil=mil+l.get_inventory(defines.inventory.lab_input).get_item_count('military-science-pack') end
local function arms(t) for _,i in pairs(t.research_unit_ingredients) do if i.name=='military-science-pack' then return true end end end
local function add(n) local t=f.technologies[n] if not t or t.researched or seen[n] or (mil<30 and arms(t)) then return end seen[n]=true
 for k in pairs(t.prerequisites) do add(k) end if #q<7 and t.prototype.research_trigger==nil then q[#q+1]=n end end
for _,n in ipairs(ARGS.words) do local base,to=n:match("^(.-)%*(%d+)$") if base then for i=1,tonumber(to) do add(base.."-"..i) end else add(n) end end
local same=#q==#f.research_queue for i,t in ipairs(f.research_queue) do if t.name~=q[i] then same=false end end
if not same then f.research_queue=q end
rcon.print("queue "..table.concat(q," "))
