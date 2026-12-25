storage.gr.goal=tonumber(ARGS.kv.n) if ARGS.kv.full then storage.gr.full=ARGS.kv.full=="1" or nil end rcon.print("goal "..storage.gr.goal.." full "..tostring(storage.gr.full))
