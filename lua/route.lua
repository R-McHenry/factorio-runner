-- The ship's timetable, as its window sets it: ARGS STOP STOP ... [wait=SECONDS]   (pause=1 stops it)
local p for _,q in pairs(game.forces.player.platforms) do p=p or q end local r={}
for _,w in ipairs(ARGS.words) do r[#r+1]={station=w,wait_conditions={{type="time",compare_type="and",ticks=60*tonumber(ARGS.kv.wait or 10)}}} end
p.schedule={current=#r,records=r} p.paused=ARGS.kv.pause=="1" rcon.print(p.name.." "..#r.." stops, weight "..p.weight)
