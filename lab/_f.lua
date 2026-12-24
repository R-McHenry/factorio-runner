local S=game.surfaces.nauvis local n=0 local log={}
for _,p in pairs{{4,-25},{13,-25},{13,-24},{4,-26},{5,-26},{5,-25},{12,-25},{5,-27},{5,-33},{4,-34},{5,-34},{6,-34},{7,-34},{8,-34},{9,-34},{10,-34}} do for _,e in pairs(S.find_entities_filtered{position={p[1]+.5,p[2]+.5},type={'pipe','pipe-to-ground'},force='player'}) do local f=e.get_fluid(1) if f and f.name=='water' then local ok,er=pcall(function() e.set_fluid(1,nil) end) if not ok then ok,er=pcall(function() e.clear_fluid_inside() end) end log[#log+1]=tostring(ok)..tostring(er) n=n+1 end end end
rcon.print(n..' '..table.concat(log,' '))
