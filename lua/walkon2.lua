-- on | off: whether walk2.lua drives the spider; walk.lua stops for good
storage.walk_on = nil storage.walk2_on = ARGS.words[1] == "on" or nil rcon.print("walk2 " .. tostring(storage.walk2_on))
