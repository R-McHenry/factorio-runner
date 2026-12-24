-- what still has to be studied for the technologies named, in order, with packs and triggers. ARGS: TECH...
local f=game.forces.player local seen,out,sum={}, {}, {}
local function go(t) if seen[t.name] or t.researched then return end seen[t.name]=true for _,p in pairs(t.prerequisites) do go(p) end
 local s={} for _,i in pairs(t.research_unit_ingredients or {}) do s[#s+1]=i.name:gsub('%-science%-pack','') sum[i.name]=(sum[i.name] or 0)+i.amount*t.research_unit_count end
 local tr=t.prototype.research_trigger out[#out+1]=t.name..(tr and (' TRIGGER '..serpent.line(tr)) or (' '..t.research_unit_count..' x '..table.concat(s,'+'))) end
for _,n in pairs(ARGS.words) do local t=f.technologies[n] if t then go(t) else rcon.print('no '..n) end end
rcon.print(table.concat(out,'\n')) rcon.print(serpent.line(sum))
