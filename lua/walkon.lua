-- on | off: whether walk.lua drives the spider
storage.walk_on = ARGS.words[1] == "on" or nil rcon.print("walk " .. tostring(storage.walk_on))
