"""lua/beat.lua: the far builder, the benches' keeper and the turrets' orders in one call. Each plan line that calls Lua makes the toolkit read the world anew
(and save a checkpoint once a minute), so three looks a minute in place of nineteen: at 15 hours that was most of a play's time."""
o = ["-- written by make_beat.py from crawl, bench and arm (once a minute)", "storage.said = {}"]
for n, words in (("crawl", ""), ("bench", ""), ("arm", "'25'")):
    o += [f"local function {n}() local ARGS = {{words = {{{words}}}, kv = {{}}}} local rcon = {{print = function(x) storage.said['{n}'] = x end}}", open(f"lua/{n}.lua").read(), "end"]
o += ["crawl() bench() if game.tick - (storage.armed or 0) >= 3600 then storage.armed = game.tick arm() end", "rcon.print(serpent.line(storage.said))"]
open("lua/beat.lua", "w").write("\n".join(o) + "\n")
