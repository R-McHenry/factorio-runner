-- ground as letters, box=X0,Y0,X1,Y1: # no building, ~ wet (landfill first), y j plantable, T plant, r rock, . dry ground
local ARGS=ARGS or {kv={},words={}} local s=game.surfaces.gleba local a,b,c,d=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") a,b,c,d=tonumber(a),tonumber(b),tonumber(c),tonumber(d)
for y=b,d do local r="" for x=a,c do local t=s.get_tile(x,y) local n=t.name local ch="." if n=="natural-yumako-soil" then ch="Y" elseif n:find("yumako") then ch="y" elseif n=="natural-jellynut-soil" then ch="J" elseif n:find("jellynut") then ch="j" elseif not s.can_place_entity{name="iron-chest",position={x+0.5,y+0.5},force="player"} then ch=t.collides_with("ground_tile") and "#" or "~" end
 r=r..ch end rcon.print(string.format("%4d ",y)..r) end
for _,q in pairs(s.find_entities_filtered{area={{a,b},{c,d}},type={"tree","plant","cliff","simple-entity"}}) do end
