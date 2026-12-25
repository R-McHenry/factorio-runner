"""gasmain.py: the eastern gas main closed again at (127,22): erf.py had put its request chest on the buried pipe's end, so all cracked gas stood locked north of it. The bench's fuel now comes in from the north, chest (124,20), hand (124,21)."""
exec(open("fsilo.py").read().split('a = S("flube")')[0])
c = S("gasmain"); c.e("pipe-to-ground", 127, 22, "S"); c.e("requester-chest", 124, 20, Q({"solid-fuel": 100})); c.e("fast-inserter", 124, 21, "N " + G("rocket-fuel", 200)); c.write()
