"""Writes kickoff_gleba.lua: the toolkit's kit, set up on Gleba (seed 88, landing at OX,OY) instead of Nauvis."""
import re
OX, OY, SEED, WELL = 62, 92, 88, (30.5, 120.5)
t = open('../fk/library/kit/kickoff.lua').read()
def r(a, b, n=1):
    global t
    assert t.count(a) == n, (a, t.count(a)); t = t.replace(a, b)
r("local S = game.get_surface('nauvis')", f"""local OX, OY = {OX}, {OY}   -- the landing site: every kit position is shifted by this

local S = game.surfaces.gleba
if not S then
  local m = game.planets.gleba.prototype.map_gen_settings
  m.seed = {SEED}
  S = game.create_surface('gleba', m)
  game.planets.gleba.associate_surface(S)
end""")
r("{{6.5, -9.5}, {11.5, -9.5}, {16.5, -9.5}}", "{{%s, %s}}  -- one well, only to open oil-processing (its trigger is mining crude oil)" % (WELL[0]-OX, WELL[1]-OY))
r("'steam-power', 'electronics'}", "'steam-power', 'electronics', 'planet-discovery-gleba'}")
r("for cx = -3, 2 do\n  for cy = -3, 2 do", "for cx = -3, 7 do\n  for cy = -3, 6 do")
r("S.force_generate_chunk_requests()", """S.force_generate_chunk_requests()
F.set_spawn_position({OX + 8, OY}, S)
F.chart(S, {{-32, -32}, {224, 192}})
for _, l in ipairs{BOOT, OIL} do for _, b in ipairs(l) do local n = #b b[n - 1] = b[n - 1] + OX b[n] = b[n] + OY end end
for _, c in ipairs(CHESTS) do c[1] = c[1] + OX c[2] = c[2] + OY end""")
r("local SPIDER = {14, 4}", f"local SPIDER = {{{14+OX}, {4+OY}}}")
r("S.find_entity('roboport', {8, 8})", "S.find_entity('roboport', {8 + OX, 8 + OY})", 2)
# the spider is counted on this surface only
open('kickoff_gleba.lua', 'w').write("-- Run 29: the kit on Gleba; written by make_kit.py from fk/library/kit/kickoff.lua\n" + t)
