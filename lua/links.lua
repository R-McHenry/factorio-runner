-- copper links between the coal station's poles (boxes) and all others; and which chests hold the items named
local s=game.surfaces.nauvis
local function mine(p) local x,y=p.x,p.y return (x>=96 and x<=138 and y>=-36 and y<=2) or false end
local function pc(p) for _,q in ipairs{{38,48},{38,52},{41,45},{47,42}} do if math.abs(p.x-q[1]-.5)<.6 and math.abs(p.y-q[2]-.5)<.6 then return true end end return false end
local o={}
for _,e in pairs(s.find_entities_filtered{type="electric-pole"}) do if mine(e.position) or pc(e.position) then for _,c in pairs(e.get_wire_connector(defines.wire_connector_id.pole_copper,true).connections) do local t=c.target.owner if not(mine(t.position) or pc(t.position)) then o[#o+1]=string.format("%s %g,%g - %s %g,%g",e.name,e.position.x,e.position.y,t.name,t.position.x,t.position.y) end end end end
for _,n in ipairs(ARGS.words) do for _,c in pairs(s.find_entities_filtered{type={"container","logistic-container"}}) do local k=c.get_item_count(n) if k>0 then o[#o+1]=n.." "..k.." in "..c.name.." "..c.position.x..","..c.position.y end end end
rcon.print(table.concat(o,"\n"))
