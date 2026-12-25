-- TEST BENCH ONLY: a landing pad item given
local c=game.surfaces.nauvis.find_entities_filtered{name="passive-provider-chest",position={62.5,-22.5}}[1] or game.surfaces.nauvis.find_entities_filtered{name="passive-provider-chest"}[1] rcon.print("b "..c.insert{name="cargo-landing-pad",count=1})
