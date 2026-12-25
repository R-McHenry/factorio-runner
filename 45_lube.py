"""Second game, step 45 (92h): lubricant in one batch. Each lubricant turn left heavy oil in the plant's shared pipe and the plastic turns after it stood dry for good. So: plastic and sulfur off, lubricant till its pipe field (3,200) is full, one flush, all back on.
Run it again when electric engines are wanted and the field is empty. 45_lube.py GAME [units]"""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def field():
    b = BP()
    for x in range(3, 11):
        for y in (3, 4): E(b, "pipe", x, y)
    for x in (3, 4, 5): E(b, "pipe", x, 6)
    return b
lube = lambda g: int(g.lua("local t=0 for _,e in pairs(S.find_entities_filtered{name='pipe',area={{0,2},{12,7}}}) do t=t+(e.get_fluid_contents().lubricant or 0) end rcon.print(math.floor(t))"))
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); want = int(sys.argv[2]) if len(sys.argv) > 2 else 2900; targets(g, 5, pipe=110); g.paste(field()); g.until("S.count_entities_filtered{name='entity-ghost',ghost_name='pipe'}==0", 1800, 10, "field")
    targets(g, 0, plastic_bar=0, sulfur=0, electric_engine_unit=1000); purge(g); t = 0
    while lube(g) < want and t < 5400: g.run(60); t += 60
    print("lubricant", lube(g), g.clock(), flush=True); targets(g, 0, plastic_bar=400, sulfur=50, electric_engine_unit=0); g.run(45); purge(g); g.run(10); purge(g)
