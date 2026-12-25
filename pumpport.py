"""pumpport.py: a roboport by the northern sea, so the two sea pumps there stand on the robots' network and can be gated (lua/pumpgate.lua)."""
exec(open("fsilo.py").read().split('a = S("flube")')[0])
c = S("pumpport"); c.e("roboport", 0, -48)
a = c.e("medium-electric-pole", -1, -43); b = c.e("medium-electric-pole", -1, -46); c.w(a, b); c.write()
