-- on= item= x= y= r=: places a 2x2 thing fits, near a point, and the tiles there
local kv=ARGS.kv local s=game.surfaces[kv.on] local x,y,r=tonumber(kv.x),tonumber(kv.y),tonumber(kv.r) local o={} for dy=-r,r do for dx=-r,r do if s.can_place_entity{name=kv.item,position={x+dx,y+dy},force="player"} then o[#o+1]=(x+dx)..","..(y+dy) end end end
local t={} for dy=-r,r,4 do for dx=-r,r,4 do local n=s.get_tile(x+dx,y+dy).name t[n]=(t[n] or 0)+1 end end
local c={} for _,e in pairs(s.find_entities_filtered{position={x,y},radius=r}) do c[e.name]=(c[e.name] or 0)+1 end
rcon.print(#o.." fit: "..table.concat(o," "):sub(1,600)) rcon.print(serpent.line(t)) rcon.print(serpent.line(c))
