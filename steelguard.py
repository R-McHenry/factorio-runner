"""steelguard.py: six guns south of the second steelworks, x 66..86: biters came through there three times and each time took belts at (76..78,80), after which the whole base ran dry of steel."""
exec(open("fsilo.py").read().split('a = S("flube")')[0])
c = S("steelguard")
for x in (67, 71, 75, 79, 83, 87): c.e("gun-turret", x, 84)
c.write()
