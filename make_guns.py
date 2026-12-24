"""Stage 16b: the raft reached Fulgora twice and was shot to pieces over it. Military science in the town: projectile damage and shooting speed. Writes guns.plan (from `overhead`)."""
from make_ride import *
d = Draw("ct_"); d.put("t", "inserter", 89, 83, "N"); d.put("t", "passive-provider-chest", 89, 84)
CAST = "on cast repeat 2m when stands lab >= 0 do game --file lua/caster.lua on=vulcanus x=131.5 y=23.5 a=copper-plate b=copper-cable ra=casting-copper rb=casting-copper-cable low=1500"
T = lambda x, y, r, n: f"game --file lua/turn.lua on=vulcanus x={x} y={y} recipe={r} limit={n}"
if __name__ == "__main__":
    save(d.layout(), "coal_tap"); LAB = "automation-science-pack=40 logistic-science-pack=40 chemical-science-pack=40 space-science-pack=40 metallurgic-science-pack=40 military-science-pack=40 on vulcanus"
    plan = ["# Stage 16b (written by make_guns.py): military science, so that the raft lives through Fulgora's sky.", "from overhead", CAST,
     "game --file spider.lua drop platform=raft x=60 y=-60 spiders=0 sulfur=94 carbonic-asteroid-chunk=2 metallic-asteroid-chunk=1 carbon=50      # her hold was full to the last slot: no ore came in, so no oxidizer, and she hung there",
     "paste out/coal_tap.fkp @0,0 ghosts on vulcanus", "paste out/pu2.fkp @0,0 ghosts on vulcanus      # processing units again: 50 a rocket", f"request @118,60 requester-chest {LAB}", f"request @127,60 requester-chest {LAB}",
     "request @113,38 requester-chest iron-plate=200 copper-plate=100 steel-plate=60 plastic-bar=100 stone-brick=100 iron-gear-wheel=20 coal=60 piercing-rounds-magazine=20 grenade=20 stone-wall=40 on vulcanus",
     "game --file lua/queue.lua stone-wall military-science-pack physical-projectile-damage-3 weapon-shooting-speed-3 physical-projectile-damage-4 weapon-shooting-speed-4 planet-discovery-gleba",
     "on wall repeat 2m when stands lab >= 0 and until walls do " + T(113, 35, "stone-wall", 200), T(110, 38, "grenade", 100),
     "[ when research military-science-pack", "  " + T(113, 41, "military-science-pack", 400), "]",
     "[ when research weapon-shooting-speed-3", "  " + T(113, 35, "iron-gear-wheel", 300) + "      # red and green packs live on this arm's gears", "]", "[ when research physical-projectile-damage-3 and research weapon-shooting-speed-3", "  save better_guns", "]", "[ at +200h", "  stop", "]", "end 20000m", ""]
    plan = [l.replace("on wall repeat 2m when stands lab >= 0 and until walls do ", "") for l in plan]
    i = plan.index(T(113, 35, "stone-wall", 200)); plan[i:i + 1] = ["[ when research stone-wall", "  " + T(113, 35, "stone-wall", 200), "]"]
    open(os.path.join(HERE, "guns.plan"), "w").write("\n".join(plan))
