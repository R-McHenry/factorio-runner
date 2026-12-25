-- the spidertron is sent by hand along the words X,Y with harvest goals: ARGS goals=a+b words
local e=game.surfaces.gleba.find_entities_filtered{name='spidertron'}[1] e.autopilot_destination=nil for _,w in ipairs(ARGS.words) do local x,y=w:match('([^,]+),([^,]+)') e.add_autopilot_destination{x+0,y+0} end
local g={} for w in (ARGS.kv.goals or ''):gmatch('[^+]+') do g[#g+1]=w end if not storage.gw then storage.gw={} end if #g>0 then storage.gw.goals=g end storage.gw.enough=tonumber(ARGS.kv.enough) rcon.print(serpent.line(e.position)..' '..serpent.line(storage.gw))
