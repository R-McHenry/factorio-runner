-- orders wild things of a planet to be gathered by the robots: on= x= y= radius= n= name=NAME[,NAME]   (the nearest n)
local kv=ARGS.kv local s=game.surfaces[kv.on] local p={tonumber(kv.x),tonumber(kv.y)} local names={} for n in kv.name:gmatch("[%w-]+") do names[#names+1]=n end
local L=s.find_entities_filtered{name=names,position=p,radius=tonumber(kv.radius or 20)} table.sort(L,function(a,b) local function d(e) return (e.position.x-p[1])^2+(e.position.y-p[2])^2 end return d(a)<d(b) end)
local n=0 for _,e in ipairs(L) do if n>=tonumber(kv.n or 10) then break end if e.minable and (e.to_be_deconstructed() or e.order_deconstruction("player")) then n=n+1 end end rcon.print("ordered "..n.." of "..#L)
