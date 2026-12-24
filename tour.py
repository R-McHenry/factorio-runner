"""tour.py: plan lines for the spider to eat a field of rocks stop by stop (its robots reach 21 cells) and bring the load home.
The stops were walked first on the map without rocks: it gets stuck where a straight line meets lava."""
HOME = (-6, -30)
FIELDS = {  # (x, y) a way point; (x, y, 1) a stop
 "d": [(100, -60), (175, -98, 1), (213, -98, 1), (251, -98, 1), (251, -60, 1), (213, -60, 1), (175, -60, 1), (175, -26, 1), (213, -26, 1), (175, -60)],
 "a": [(50, 159, 1), (88, 159, 1), (126, 159, 1), (126, 197, 1), (88, 197, 1), (50, 197, 1), (50, 235, 1), (88, 235, 1), (126, 235, 1)],
 "b": [(150, 134, 1), (175, 134, 1), (213, 134, 1), (251, 134, 1), (251, 172, 1), (213, 172, 1), (175, 172, 1), (175, 210, 1), (213, 210, 1), (251, 210, 1)],
 "c": [(-75, 84, 1), (-37, 84, 1), (1, 84, 1), (1, 122, 1), (-37, 122, 1), (-75, 122, 1), (-75, 160, 1), (-37, 160, 1), (1, 160, 1)],
 "e": [(100, -60), (175, -60), (180, -25, 1), (217, -20), (255, -5, 1), (260, 35, 1), (235, 70, 1), (260, 80), (285, 120, 1), (245, 175, 1), (213, 134), (150, 134)],
 "f": [(50, 130, 1), (90, 195, 1), (85, 240, 1), (1, 160), (-55, 150, 1)],
 # the second round: a full trunk had left half of the ore on the ground; short trips, two to four stops each
 "g": [(100, -60), (175, -60), (180, -20, 1), (217, -20, 1), (255, -5, 1), (175, -60)],
 "h": [(50, 130), (60, 175, 1), (95, 175, 1), (90, 205, 1), (50, 205, 1)],
 "i": [(150, 134), (213, 134), (213, 172, 1), (245, 175, 1), (251, 210, 1), (213, 210, 1), (213, 134)],
 "j": [(150, 134), (213, 134), (260, 80), (235, 65, 1), (285, 120, 1), (213, 134)],
 "k": [(1, 150, 1), (-20, 130, 1), (-57, 140, 1)],
 "l": [(50, 130, 1), (60, 150, 1), (88, 235, 1), (175, 210, 1), (175, 172, 1)]}
S = "game --file ../fk/library/spider.lua"
def tour(name, wait=45):
    L = []
    for n, p in enumerate(FIELDS[name] + [HOME]):
        L += [f"  t{name}{n}: {S} go {p[0]},{p[1]}", "  at +3s", "  when arrived kit-spider or time >= 400m"]
        if len(p) == 3: L += [f"  t{name}{n}c: {S} clear radius=21", f"  at +{wait}s"]
    return "\n".join(L + [f"  t{name}r: {S} requests construction-robot=10:10", f"  t{name}x: {S} trash unrequested=yes", "  at +90s"])
