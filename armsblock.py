"""armsblock: guns, rounds and rockets made on the belts themselves. Robots carry two plates a trip, a gun takes fifty: by hand it was 25 trips."""
from works import *
from run import Workshop
def block():
    """South of the row of iron (y 3) and copper (y 4) that runs west to the blue works, and between that iron and the copper row of the space works."""
    S = Sheet2(); A = "assembling-machine-2"; L = "long-handed-inserter"; I = "inserter"; P = "passive-provider-chest"
    S.tile(A, 113, 6, recipe="iron-gear-wheel"); S.tile(L, 114, 5, 0); S.tile(I, 116, 7, 12); S.tile(A, 117, 6, recipe="gun-turret"); S.tile(I, 117, 5, 0); S.tile(L, 118, 5, 0); S.tile(I, 120, 7, 12); S.tile(P, 121, 7, bar=4)   # guns
    S.chain(MP, [(113, 9), (116, 5), (120, 5)])
    S.tile(A, 134, 5, recipe="firearm-magazine"); S.tile(I, 135, 4, 0); S.tile(I, 137, 7, 12); S.tile(A, 138, 7, recipe="piercing-rounds-magazine"); S.tile(L, 139, 10, 8); S.tile(I, 139, 6, 8); S.tile(P, 139, 5, bar=8)         # rounds
    S.tile(A, 146, 5, recipe="rocket"); S.tile(I, 147, 4, 0); S.tile(I, 147, 8, 0); S.tile(P, 147, 9, bar=10)                                                                                                    # rockets
    S.chain(MP, [(141, 10), (137, 5)]); S.chain(MP, [(141, 10), (149, 7)]); return S
def steel_row(n=15, x0=126, west=False):
    """Furnaces on the plate belt (y 3), hand to hand, steel west along y -2 into a provider chest. Robots bring the little coal they need."""
    S = Sheet2()
    for i in range(n): x = x0 + 2 * i; S.tile("inserter", x, 2, 8); S.tile("stone-furnace", x, 0); S.tile("inserter", x, -1, 8)
    k = S.chain(MP, [(x0 + 1 + 6 * i, 2) for i in range((n + 2) // 3)])
    if west: S.wire(k[-1], S.tile(MP, 124, 2)); return S
    S.belt((x0 + 2 * n - 1, -2), (99, -2)); S.tile("fast-inserter", 98, -2, 4); S.tile("passive-provider-chest", 97, -2)
    S.chain(MP, [(x0 + 1, 2), (124, 2)]); S.chain(MP, [(113, -4), (106, -3), (100, -3)]); return S
FEED = [(139, 8, "steel-plate", 100, 30), (147, 6, "explosives", 50, 25), (147, 6, "iron-plate", 100, 20)]
def feed(r):
    """The one thing of each that no belt here carries is brought by robots, a stack at a time."""
    for x, y, i, n, low in FEED:
        if int(r.lua(f"local S=game.surfaces.nauvis local e=S.find_entities_filtered{{type='assembling-machine',position={{{x}+.5,{y}+.5}},radius=0.4}}[1] if not e or S.count_entities_filtered{{type='item-request-proxy',position=e.position,radius=0.8}}>0 then rcon.print(999) return end rcon.print(e.get_inventory(defines.inventory.crafter_input).get_item_count('{i}'))")) < low and r.stock(i) > (400 if i == 'steel-plate' else 0): r.carry(x, y, i, min(n, r.stock(i)), name="assembling-machine-2")
def on_belts():
    """What the block makes the benches need not."""
    Workshop.RAW = Workshop.RAW | {"gun-turret", "piercing-rounds-magazine"}
