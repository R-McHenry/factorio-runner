-- sends the spider for fruit once more (gleba_run stages 2 to 6)
local s=game.surfaces.gleba local sp=s.find_entities_filtered{name="spidertron"}[1] storage.gr={k=2,n=0,z=0,only=true} sp.autopilot_destination=nil sp.add_autopilot_destination{-22,219} rcon.print("off")
