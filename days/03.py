from tie import knot
A = "Assembler<entity=assembling-machine-1, recipe="
print(f"""
# --- day 4: green. Labs in the empty north, green packs in the empty east, iron from the field's south end
import LabCell4 from "lib.fk"
rp_stone = Port @(49, -9)
labs = Stack<cell=LabCell4, p1=automation-science-pack, p2=logistic-science-pack, p3=military-science-pack, p4=chemical-science-pack, p5=production-science-pack, p6=utility-science-pack, p7=space-science-pack, p8=metallurgic-science-pack, n=8> @(4, -21)
{knot("kb", 24, 42, n=("splitter", 30), e=("lab", 14), s=("underground-belt", 100), w=("stone-furnace", 24))}
stone_d1 = Drill<item=stone> @(60, -12)
stone_d2 = Drill<item=stone> @(60, -16, rot 2)
stone0 = Provider @(54, -4)
more stone: stone_d1.out, stone_d2.out -> kb_w.feed rate=0.4/s, stone0.fill rate=0.3/s
red3 = {A}automation-science-pack> @(-2, 20)
red4 = {A}automation-science-pack> @(-8, 21)
red5 = {A}automation-science-pack> @(-3, 14)
gear2 = {A}iron-gear-wheel> @(20, 34)
gi = {A}inserter> @(38, -2)
gb = {A}transport-belt> @(44, 0)
{chr(10).join(f"green{i+1} = {A}logistic-science-pack> @({x}, {y})" for i, (x, y) in enumerate([(38,4),(43,6),(38,10),(44,12),(39,16),(45,18)]))}
fs3 = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n=12> @(-36, 57)
{chr(10).join(f"fe_e{i} = Drill<item=iron-ore> @({x}, 79, rot 2){chr(10)}fe_f{i} = Drill<item=iron-ore> @({x}, 83)" for i, x in enumerate([-30,-27,-24,-21]))}
co_d3 = Drill<item=coal> @(40, 56, rot 3)
steel = Stack<cell=SmeltCell, recipe=steel-plate, ore=iron-plate, fuel=coal, out=steel-plate, n=6> @(-30, 43)
steel0 = Provider @(-10, 47)
more feore3: {", ".join(f"fe_{k}{i}.out" for i in range(4) for k in "ef")} -> fs3[0].ore_in
more coal3: co_d3.out -> fs3[0].fuel_in, steel[0].fuel_in
more feplate3: fs3[-1].p_out -> steel[0].ore_in, gear2.feed, gi.feed rate=0.5/s, gb.feed rate=0.25/s, kb_n.feed rate=0.1/s, kb_s.feed rate=0.3/s
more steel: steel[-1].p_out -> steel0.fill
more gear2: gear2.take -> gi.feed rate=0.5/s, gb.feed rate=0.25/s, kb_e.feed rate=0.1/s
more gear: -> red3.feed, red4.feed, red5.feed
more cuplate: -> red3.feed, red4.feed, red5.feed
more circuit: -> gi.feed rate=0.5/s, kb_n.feed rate=0.1/s, kb_e.feed rate=0.1/s
more gib: gi.take -> green1.feed, green2.feed, green3.feed, green4.feed, green5.feed, green6.feed
more gbb: gb.take -> green1.feed, green2.feed, green3.feed, green4.feed, green5.feed, green6.feed, kb_n.feed rate=0.1/s, kb_e.feed rate=0.05/s, kb_s.feed rate=0.1/s
more green: green1.take, green2.take, green3.take, green4.take, green5.take, green6.take -> labs[0].i2
more red_up: red3.take, red4.take, red5.take -> labs[0].i1
""")
