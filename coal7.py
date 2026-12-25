"""coal7.py: two more drills on the home coal: one at (51,55), for which the labs' loop dives under x=52, y 57 -> 52 (its overflow hands and chests there go), and one at (52,61), whose coal goes under the loop to the station's belt."""
exec(open("fsilo.py").read().split('a = S("flube")')[0])
c = S("coal7"); K = "connect_to_logistic_network=true logistic_condition='" + '{"first_signal":{"type":"item","name":"coal"},"comparator":"<","constant":3000}' + "'"
c.e("underground-belt", 52, 57, "N ug=in"); c.e("underground-belt", 52, 52, "N ug=out")
c.e("electric-mining-drill", 51, 55, "E " + K)
c.e("electric-mining-drill", 52, 61, "N " + K); c.e("transport-belt", 52, 59, "E"); c.e("underground-belt", 53, 59, "N ug=in"); c.e("underground-belt", 53, 57, "N ug=out")
c.write()
