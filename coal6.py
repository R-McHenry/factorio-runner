"""coal6.py: the coal face turned round one belt row at y=52 (x 59 -> 54, onto coal5's belt x=53): drills above and below it. Two labs at x 57..59 (rows 48 and 54), the dead drill (55,55) and the nearly empty one (55,52) go first (lua/coal6.lua)."""
exec(open("fsilo.py").read().split('a = S("flube")')[0])
c = S("coal6"); K = "connect_to_logistic_network=true logistic_condition='" + '{"first_signal":{"type":"item","name":"coal"},"comparator":"<","constant":3000}' + "'"
for x in range(59, 53, -1): c.e("transport-belt", x, 52, "W")
c.e("electric-mining-drill", 58, 50, "S " + K)
for x in (55, 58): c.e("electric-mining-drill", x, 54, "N " + K)
a = c.e("medium-electric-pole", 57, 48); b = c.e("medium-electric-pole", 60, 47); d = c.e("medium-electric-pole", 56, 56); e = c.e("medium-electric-pole", 60, 57); c.w(a, b); c.w(d, e)
c.write()
