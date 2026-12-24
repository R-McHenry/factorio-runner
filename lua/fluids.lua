-- pipes, plants and tanks with their fluid: ARGS words x0,y0,x1,y1
local a,b,c,d=ARGS.words[1]:match('([-%d]+),([-%d]+),([-%d]+),([-%d]+)') local s=game.surfaces.fulgora
for _,e in pairs(s.find_entities_filtered{area={{a,b},{c,d}},type={'pipe','pipe-to-ground','assembling-machine','storage-tank','furnace'}}) do local t={} for i=1,e.fluids_count or 0 do local f=e.get_fluid(i) if f then t[#t+1]=f.name..'='..math.floor(f.amount) end end if #t>0 then rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..table.concat(t,' ')) end end
