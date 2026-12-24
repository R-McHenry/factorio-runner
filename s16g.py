"""Rounds ordered into every gun of the outer stands, by the toolkit's arm.lua: robots fill what is down to a third."""
STANDS = ["5,-230,65,-145", "26,-125,90,-70", "262,-80,320,-28", "145,-50,155,12", "60,-76,140,-42", "196,-55,250,-30", "-60,-112,14,-46", "-100,-45,-55,30", "95,-20,120,35", "-170,60,-60,105", "22,-68,35,-60"]
def guns(n=30): return "".join(f"on arm{i} repeat 10m when have piercing-rounds-magazine >= 60 do game --file ../spine/lua/arm.lua {b} piercing-rounds-magazine={n}\n" for i, b in enumerate(STANDS))
