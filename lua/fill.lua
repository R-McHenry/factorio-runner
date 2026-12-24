-- landfill ordered onto cells: X,Y X,Y ... (or box=X0,Y0,X1,Y1); robots bring it
local ARGS=ARGS or {kv={},words={}} local s=game.surfaces.gleba local n=0 local function f(x,y) if s.get_tile(x,y).collides_with("water_tile") or not s.can_place_entity{name="iron-chest",position={x+0.5,y+0.5},force="player"} then s.create_entity{name="tile-ghost",inner_name="landfill",position={x+0.5,y+0.5},force="player",expires=false} n=n+1 end end
for _,w in pairs(ARGS.words) do local x,y=w:match("^(-?%d+),(-?%d+)$") if x then f(tonumber(x),tonumber(y)) end end
if ARGS.kv.box then local a,b,c,d=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") for x=tonumber(a),tonumber(c) do for y=tonumber(b),tonumber(d) do f(x,y) end end end rcon.print(n.." cells of landfill ordered")
