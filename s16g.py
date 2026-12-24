"""Rounds ordered into every gun of the outer stands, by the toolkit's arm.lua: robots fill what is down to a third."""
STANDS = ["-175,-60,-1,112", "0,-240,60,-60", "0,40,150,115", "60,-125,330,45", "-60,-112,-1,-61"]
def guns(n=30): return "".join(f"on arm{i} repeat 10m when have piercing-rounds-magazine >= 60 do game --file ../spine/lua/arm.lua {b} piercing-rounds-magazine={n}\n" for i, b in enumerate(STANDS))
