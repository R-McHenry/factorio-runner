-- a request chest throws out what it does not ask for: on= at=x,y
local x,y=ARGS.kv.at:match("([^,]+),([^,]+)") for _,e in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{type="logistic-container",position={tonumber(x)+.5,tonumber(y)+.5},radius=.4}) do local p=e.get_requester_point() p.trash_not_requested=true rcon.print(e.name.." loose") end
