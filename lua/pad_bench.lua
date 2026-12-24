-- BENCH ONLY: a landing pad for free
local e=game.surfaces.gleba.find_entities_filtered{name="storage-chest",position={47.5,79.5},radius=.4}[1] rcon.print(e.insert{name="cargo-landing-pad",count=1})
