"""greentap.py: two hands from ring 1 to the store for green packs (store < 600). Ring 1 stood full at 40 with its eight makers shut while the labs lacked green; the labs' port on ring 3 (lua/port2.lua at 51,50) draws on the store."""
exec(open("fsilo.py").read().split('a = S("flube")')[0])
c = S("greentap")
for x in (-19, 33): c.e("fast-inserter", x, 37, "S use_filters=true filters=logistic-science-pack " + G("logistic-science-pack", 600)); c.e("storage-chest", x, 36)
c.write()
