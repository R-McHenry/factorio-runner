-- takes the kit spider out of the far builder's hands (off) or gives it back (on)
storage.crawl_off = ARGS.words[1] == "off" and true or nil rcon.print("far builder " .. (storage.crawl_off and "off" or "on"))
