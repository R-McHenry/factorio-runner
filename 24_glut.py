"""Step 24 (95h): storage full of solid fuel again. Relief runs only while plastic or sulfur is short; two request chests take 2,300 each out of the stock's way."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s18 = importlib.import_module("18_storage"); from brain import *
PACKS = {f"{k}-science-pack": 6 for k in ("automation", "logistic", "chemical", "production")}
free = lambda g: g.lua("local a,n=0,0 for _,c in pairs(S.find_entities_filtered{name='storage-chest'}) do a=a+c.get_inventory(1).count_empty_stacks() n=n+1 end rcon.print('empty stacks '..a..' in '..n)")
def sinks(xs, y=12):
    b = BP()
    for x in xs: E(b, "requester-chest", x, y, **req({"solid-fuel": 2300}))
    return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); h.request(-1, 27, {**PACKS, "solid-fuel": 2100}); relay(g, s18.s9.whole()); g.run(300); print(free(g))
    g.paste(sinks((22, 23))); g.run(600); print(free(g), h.status()[-300:]); h.request(-1, 27, PACKS); g.run(300); print(free(g)); g.save("s24")
