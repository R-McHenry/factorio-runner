"""coaltap.py: coal for the store off the station's feed belt (106,-14), under 500 in the store: the northern plastic plant had 15,000 gas and no coal, as no coal came to the robots any more."""
exec(open("fsilo.py").read().split('a = S("flube")')[0])
c = S("coaltap"); c.e("fast-inserter", 106, -15, "S " + G("coal", 500)); c.e("storage-chest", 106, -16)
a = c.e("medium-electric-pole", 105, -16); b = c.e("big-electric-pole", 106, -17); c.w(a, b); c.write()
