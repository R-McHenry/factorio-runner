"""Step 20 (82h): the one pumpjack's well is down to a fifth, the refinery waits for crude 88 of 100 looks and plastic stands at 0: a real stall. Limit raised: pumpjacks 1 -> 3, on the two fresh wells."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s18 = importlib.import_module("18_storage"); from brain import *
s18.s9.WELLS[0] = 3
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = s18.s9.whole(); reg = lambda x, y, n: 4 <= x < 18 and -14 <= y < -4 and n in ("pipe", "pipe-to-ground", "pumpjack")
    if len(sys.argv) < 3: print({n: k for n, k in s18.s7.count(b.part(reg)).items()}); sys.exit()
    targets(g, 10, pumpjack=2); targets(g, 5, pipe_to_ground=8, pipe=60); print(bring(g, {"pumpjack": 2, "pipe-to-ground": 4}, 7200), g.clock(), flush=True); targets(g, 10, pumpjack=0)
    strip(g, b, "{{4,-14},{18,-4}}", kinds=("pipe", "pipe-to-ground")); g.paste(b.part(reg)); built(g, 1800, "three wells"); targets(g, 5, pipe_to_ground=0, pipe=20); g.run(300)
    print(foul(g) or "clean", g.lua("local e=S.find_entity('oil-refinery',{9.5,-16.5}) rcon.print(e.status..' '..serpent.line(e.get_fluid_contents()))")); g.save("s20")
