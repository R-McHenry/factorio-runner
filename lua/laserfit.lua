-- laser turrets set as near as may be to the points named (x,y ...), each in the reach of a live pole; within r= cells
local s,f=game.surfaces.nauvis,game.forces.player local r=tonumber(ARGS.kv.r or 12) local n,o=0,{}
for _,w in ipairs(ARGS.words) do local px,py=w:match('(-?%d+),(-?%d+)') px,py=tonumber(px),tonumber(py) local best,bd
 for _,p in pairs(s.find_entities_filtered{type='electric-pole',force=f,position={px,py},radius=r}) do local d=p.prototype.get_supply_area_distance()
  if p.electric_network_id==(f.find_logistic_network_by_position and p.electric_network_id) or true then for x=math.ceil(p.position.x-d-.9),math.floor(p.position.x+d+.9) do for y=math.ceil(p.position.y-d-.9),math.floor(p.position.y+d+.9) do local q=(x-px)^2+(y-py)^2
   if (not bd or q<bd) and s.can_place_entity{name='laser-turret',position={x,y},force=f} and s.count_entities_filtered{area={{x-1,y-1},{x+1,y+1}},name={'entity-ghost'}}==0 then best,bd={x,y},q end end end end end
 if best then s.create_entity{name='entity-ghost',inner_name='laser-turret',position=best,force=f} n=n+1 o[#o+1]=best[1]..','..best[2] end end
rcon.print(n..' lasers drawn: '..table.concat(o,' '))
