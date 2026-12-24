local s=game.surfaces.vulcanus s.request_to_generate_chunks({-100,20},5) s.force_generate_chunk_requests() for _,e in pairs(s.find_entities_filtered{type={"simple-entity","tree"}}) do e.destroy() end local o={}
for y=-90,129 do local r={} for x=-130,199 do r[#r+1]= s.can_place_entity{name='transport-belt',position={x+.5,y+.5},force='player',build_check_type=defines.build_check_type.manual_ghost} and '.' or '#' end o[#o+1]=table.concat(r) end
helpers.write_file('blocked.txt',table.concat(o,'\n'),false)
rcon.print('ok')
