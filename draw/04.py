from tie import knot
from fit import Site
S = Site('s04')
A = "Assembler<entity=assembling-machine-1, recipe="
nl = "\n"
print("# --- day 5: a third iron row on the far side of the field, brick by the stone, and three knots for what oil will want")
fe = S.mine("fe_g", "iron-ore", 4, (-28, 76)); k4 = S.mine("co_g", "coal", 1, (48, 62)); k5 = S.mine("co_h", "coal", 1, (54, 46)); st = S.mine("stone_g", "stone", 2, (66, -14))
f4 = S.stack(10, (-44, 82), 3); br = S.stack(2, (46, -22)); kc = S.knot((-24, 3), 3); kd = S.knot((-26, -12), 3); g3 = S.am((-30, 0)); g4 = S.am((34, -9)); ke = S.knot((27, -8), 3); sk = S.am((kc[0] - 7, kc[1] + 4)); a1 = S.fit((0, 0, 0, 0), (kd[0], kd[1] + 6), net=True)
print(f"""
fs4 = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n=10> @({f4[0]}, {f4[1]}, rot 3)
brick = Stack<cell=SmeltCell, recipe=stone-brick, ore=stone, fuel=coal, out=stone-brick, n=2> @({br[0]}, {br[1]})
brick0 = Chest<entity=storage-chest> @(43, -13)
gear3 = {A}iron-gear-wheel> @({g3[0]}, {g3[1]})
gear4 = {A}iron-gear-wheel> @({g4[0]}, {g4[1]})
stick = {A}iron-stick> @({sk[0]}, {sk[1]})
{knot("kc", *kc, n=("pipe", 250), e=("pipe-to-ground", 100), s=("medium-electric-pole", 60), w=("long-handed-inserter", 50))}
{knot("kd", *kd, n=("gun-turret", 40), e=("firearm-magazine", 600), s=("assembling-machine-2", 40), w=("chemical-plant", 10))}
{knot("ke", *ke, n=("oil-refinery", 3), e=("pumpjack", 3), s=("storage-tank", 4), w=("steel-furnace", 20))}
am1 = Requester<item=assembling-machine-1, count=4> @({a1[0]}, {a1[1]})
more feore4: {fe} -> fs4[0].ore_in
more coal4: {k4} -> fs4[0].fuel_in
more coal5: {k5} -> brick[0].fuel_in
more stone5: {st} -> brick[0].ore_in
more brick: brick[-1].p_out -> brick0.fill, ke_n.feed rate=0.1/s, ke_w.feed rate=0.2/s
more feplate4: fs4[-1].p_out -> gear3.feed, stick.feed rate=0.2/s, kc_n.feed rate=0.5/s, kc_e.feed rate=0.1/s, kc_w.feed rate=0.1/s, kd_n.feed rate=0.2/s, kd_e.feed rate=0.4/s, ke_s.feed rate=0.1/s, gear4.feed rate=0.4/s
more sticks: stick.take -> kc_s.feed rate=0.3/s
more gear3: gear3.take -> kc_w.feed rate=0.1/s, kd_n.feed rate=0.1/s, kd_s.feed rate=0.1/s, kd_w.feed rate=0.1/s
more gear4: gear4.take -> ke_n.feed rate=0.1/s, ke_e.feed rate=0.1/s
more circuit: -> kd_s.feed rate=0.1/s, kd_w.feed rate=0.1/s, ke_n.feed rate=0.1/s, ke_e.feed rate=0.1/s
more steel: -> kc_s.feed rate=0.1/s, kd_s.feed rate=0.1/s, kd_w.feed rate=0.1/s, ke_n.feed rate=0.1/s, ke_e.feed rate=0.1/s, ke_s.feed rate=0.05/s, ke_w.feed rate=0.1/s
more pipes: kc_n.take -> kc_e.feed rate=0.2/s, kd_w.feed rate=0.1/s, ke_n.feed rate=0.1/s, ke_e.feed rate=0.1/s
more cuplate: -> kd_n.feed rate=0.1/s, kc_s.feed rate=0.1/s
more hands: ka_e.take -> kc_w.feed rate=0.1/s
more am1: am1.take rate=0.2/s -> kd_s.feed rate=0.1/s
""")
