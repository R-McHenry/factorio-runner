"""Second game, step 35 (63h43): the copper drill and one iron drill on empty ground, copper plates at 0 (a real stall). Both go to fresh copper beside the belt that is there, two more come with them: electric drills 9 -> 11."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def copper():
    b = BP()
    for x, y, d in ((-44, 27, 8), (-41, 27, 8), (-43, 31, 0), (-40, 31, 0)): E(b, "electric-mining-drill", x, y, d, w=3, h=3)
    return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); left = lambda: int(g.lua("rcon.print(S.count_entities_filtered{name='entity-ghost',ghost_name='electric-mining-drill'})"))
    g.lua("for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill'}) do if e.status==defines.entity_status.no_minable_resources then e.order_deconstruction(F) end end")
    spid(g, "go", "-9,71"); g.until("S.count_entities_filtered{name='electric-mining-drill',to_be_deconstructed=true}<=1", 300, 5, "iron drill up")
    spid(g, "go", "-36,38"); g.until("S.count_entities_filtered{name='electric-mining-drill',to_be_deconstructed=true}==0", 300, 5, "copper drill up"); g.paste(copper()); g.run(60); print("ghosts", left(), g.clock(), flush=True)
    if left():
        n = left(); targets(g, 5, electric_mining_drill=n); spid(g, "go", "14,4"); print(bring(g, {"electric-mining-drill": n}, 10800), g.clock(), flush=True); targets(g, 5, electric_mining_drill=0)
        fetch(g, {"electric-mining-drill": n}); spid(g, "go", "-36,38"); g.until("S.count_entities_filtered{name='entity-ghost',ghost_name='electric-mining-drill'}==0", 600, 5, "drills")
    spid(g, "go", "14,4"); g.run(60); print(left(), Hand(g).status()[:400], g.clock()); g.save("s35")
