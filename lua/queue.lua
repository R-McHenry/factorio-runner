-- the research queue, set afresh: ARGS names
local f=game.forces.player while f.current_research do f.cancel_current_research() end local o={} for _,n in pairs(ARGS.words) do local t=f.technologies[n] if t and not t.researched and f.add_research(n) then o[#o+1]=n end end rcon.print('queue '..table.concat(o,' '))
