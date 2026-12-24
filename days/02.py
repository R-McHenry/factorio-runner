from tie import knot
print(f"""
# --- day 3: electric drills, a second furnace row where the trees end, and the first knots
import Knot from "lib.fk"
fe_d1 = Drill<item=iron-ore> @(-16, 72)
fe_d2 = Drill<item=iron-ore> @(-19, 73)
fe_d3 = Drill<item=iron-ore> @(-17, 68, rot 2)
fe_d4 = Drill<item=iron-ore> @(-20, 69, rot 2)
fe_d5 = Drill<item=iron-ore> @(-3, 72)
fe_d6 = Drill<item=iron-ore> @(-23, 73)
cu_d1 = Drill<item=copper-ore> @(-47, 32)
cu_d2 = Drill<item=copper-ore> @(-47, 28, rot 2)
cu_d3 = Drill<item=copper-ore> @(-50, 32)
co_d1 = Drill<item=coal> @(48, 52, rot 3)
co_d2 = Drill<item=coal> @(48, 55, rot 3)
fs2 = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n=8> @(14, 58, rot 3)
cs2 = Stack<cell=SmeltCell, recipe=copper-plate, ore=copper-ore, fuel=coal, out=copper-plate, n=4> @(-31, 34)
more coal: co_d1.out, co_d2.out -> fs2[0].fuel_in, cs2[0].fuel_in
gear1 = Assembler<entity=assembling-machine-1, recipe=iron-gear-wheel> @(2, 44)
cab1 = Assembler<entity=assembling-machine-1, recipe=copper-cable> @(-18, 33)
cab2 = Assembler<entity=assembling-machine-1, recipe=copper-cable> @(-14, 29)
ec1 = Assembler<entity=assembling-machine-1, recipe=electronic-circuit> @(-14, 33)
{knot("ka", 0, 36, n=("transport-belt", 1100), e=("inserter", 200), s=("assembling-machine-1", 40), w=("electric-mining-drill", 24))}
red1 = Assembler<entity=assembling-machine-1, recipe=automation-science-pack> @(3, 25)
red2 = Assembler<entity=assembling-machine-1, recipe=automation-science-pack> @(8, 27)
more cable: cab1.take, cab2.take -> ec1.feed
more gear: gear1.take -> ka_n.feed rate=0.2/s, ka_e.feed rate=0.1/s, ka_s.feed rate=0.1/s, ka_w.feed rate=0.1/s, red1.feed, red2.feed
more circuit: ec1.take -> ka_e.feed rate=0.1/s, ka_s.feed rate=0.1/s, ka_w.feed rate=0.1/s
more feore2: fe_d1.out, fe_d2.out, fe_d3.out, fe_d4.out, fe_d5.out, fe_d6.out -> fs2[0].ore_in
more cuore2: cu_d1.out, cu_d2.out, cu_d3.out -> cs2[0].ore_in
more feplate: fs2[-1].p_out -> gear1.feed, ec1.feed, ka_n.feed rate=0.2/s, ka_e.feed rate=0.1/s, ka_s.feed rate=0.2/s, ka_w.feed rate=0.2/s
more cuplate: cs2[-1].p_out -> cab1.feed, cab2.feed, red1.feed, red2.feed
more red: red1.take, red2.take -> lab1.feed
""")
