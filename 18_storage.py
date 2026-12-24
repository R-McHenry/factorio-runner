"""Step 18 (60h31): all storage chests full of solid fuel, the plant stopped with them. Assembler 1 learns chests and bulk inserters; a field of storage chests in the east."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s15 = importlib.import_module("15_mines"); s9 = s15.s9; s7 = s9.s7; from brain import *
i = s7.AM1.index("engine-unit"); s7.AM1[i:i] = ["steel-chest", "storage-chest", "passive-provider-chest", "active-provider-chest", "bulk-inserter", "fast-inserter", "stone-furnace", "boiler", "assembling-machine-1"]
s7.T1.update({"steel-chest": 0, "fast-inserter": 0})
def field(n):
    b = BP()
    for k in range(n): E(b, "storage-chest", 22+k % 11, 6+2*(k//11))
    return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); n = 33; relay(g, s9.whole(), r5={"steel-chest": 4, "storage-chest": 10, "decider-combinator": 6}); print(Hand(g).stock("decider-combinator"))
    g.paste(field(n)); left = lambda: int(g.lua("rcon.print(S.count_entities_filtered{name='entity-ghost'})")); t0 = g.tick()
    while left() and g.tick()-t0 < 3*216000: g.run(300)
    targets(g, 5, steel_chest=0, storage_chest=0, decider_combinator=2); print("ghosts left", left(), g.clock(), g.lua("local a,n=0,0 for _,c in pairs(S.find_entities_filtered{name='storage-chest'}) do a=a+c.get_inventory(1).count_empty_stacks() n=n+1 end rcon.print('empty stacks '..a..' in '..n)")); g.save("s18")
