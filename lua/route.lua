-- A ship's timetable, as its schedule window writes it. ARGS name=PLATFORM PLANET:COND,COND ...   COND: ITEM>N ITEM<N quiet>SECONDS time>SECONDS loaded
local p for _,q in pairs(game.forces.player.platforms) do if q.name==ARGS.kv.name then p=q end end if not p then rcon.print("no platform") return end
local r={} for _,w in ipairs(ARGS.words) do local pl,c=w:match("([^:]+):(.*)") local t={}
 for x in c:gmatch("[^,]+") do local a,o,n=x:match("([%w-]+)([<>])(%d+)")
  if x=="loaded" then t[#t+1]={type="all_requests_satisfied",compare_type="and"} elseif a=="quiet" then t[#t+1]={type="inactivity",compare_type="and",ticks=n*60} elseif a=="time" then t[#t+1]={type="time",compare_type="and",ticks=n*60}
  else t[#t+1]={type="item_count",compare_type="and",condition={first_signal={type="item",name=a},comparator=o,constant=tonumber(n)}} end end
 r[#r+1]={station=pl,wait_conditions=t} end
p.schedule={current=1,records=r} p.paused=false rcon.print(p.name.." stops "..#r)
