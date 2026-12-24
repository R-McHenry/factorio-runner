"""What of a stage does not stand (nor wait as a ghost): python challenge/missing.py FOLDER STAGE SURFACE"""
import subprocess, sys, collections
fo, st, su = sys.argv[1:4]
open("/tmp/ls.lua", "w").write("""local s=game.surfaces["%s"] local t={} for _,e in pairs(s.find_entities_filtered{force="player"}) do local g=e.type=="entity-ghost" t[#t+1]=(g and e.ghost_name or e.name)..","..math.floor(e.position.x)..","..math.floor(e.position.y) end rcon.print(table.concat(t," "))""" % su)
o = subprocess.run(["python", "-m", "fk", "game", "--sim", "--folder", ".game/" + fo, "--file", "/tmp/ls.lua"], capture_output=True, text=True).stdout
have = set(o.split()); n = collections.Counter(); L = []
for l in open(f"challenge/out/{st}.fkp"):
    p = l.split()
    if p[0] == "e" and f"{p[2]},{p[3]}" not in have: n[p[2]] += 1; L.append((p[1], p[2], p[3]))
print(dict(n)); print(L[:int(sys.argv[4]) if len(sys.argv) > 4 else 25])
