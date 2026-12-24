-- the hub sends its speed as signal S on its red wire; the wire goes to the valve and to the hands that count: ARGS surface=platform-N x,y ...
local s=game.surfaces[ARGS.kv.surface] local hub=s.platform.hub local b=hub.get_or_create_control_behavior() b.read_contents=true b.read_speed=true b.speed_signal={type='virtual',name='signal-S'}
local id=defines.wire_connector_id.circuit_red local o={}
for _,w in pairs(ARGS.words) do local x,y=w:match('(-?%d+),(-?%d+)') local e=s.find_entities_filtered{area={{x+.2,y+.2},{x+.8,y+.8}},force='player',type={'inserter','pump'}}[1] if e then hub.get_wire_connector(id,true).connect_to(e.get_wire_connector(id,true),false) o[#o+1]=e.name else o[#o+1]='nothing at '..w end end rcon.print(table.concat(o,' '))
