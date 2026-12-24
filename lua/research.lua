-- research.lua TECH ...: the force's queue is the first seven of these not known yet, in this order, their prerequisites before them
local f=game.forces.player local q,seen={},{}
local function add(n) local t=f.technologies[n] if not t or t.researched or seen[n] then return end seen[n]=true
 for k in pairs(t.prerequisites) do add(k) end if #q<7 and t.prototype.research_trigger==nil then q[#q+1]=n end end
for _,n in ipairs(ARGS.words) do local base,to=n:match("^(.-)%*(%d+)$") if base then for i=1,tonumber(to) do add(base.."-"..i) end else add(n) end end
local same=#q==#f.research_queue for i,t in ipairs(f.research_queue) do if t.name~=q[i] then same=false end end
if not same then f.research_queue=q end
rcon.print("queue "..table.concat(q," "))
