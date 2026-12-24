"""Writes lua/flush.lua: every pipe of the oil works and the fluid it is drawn for; what holds another is flushed, as the flush button of a pipe's window does. (Pipes built one by one can pair wrongly for a moment and lock a line to the wrong fluid.)"""
from fk.api import read_layout
import sys
F = {"acid": "sulfuric-acid", "crude": "crude-oil", "gas": "petroleum-gas", "heavy": "heavy-oil", "light": "light-oil", "lube": "lubricant", "water": "water"}
l = read_layout("out/oil2_raw.fkp"); T = []
for k, e in l.entities.items():
    if e.name in ("pipe", "pipe-to-ground"): x, y = l.xy(e); T.append('{%d,%d,"%s"}' % (x, y, F[k.strip("~").split("/")[0]]))
open("lua/flush.lua", "w").write("-- written by mkflush.py\nlocal n,miss=0,0 for _,t in ipairs{" + ",".join(T) + """} do local e=game.surfaces.nauvis.find_entities_filtered{position={t[1]+.5,t[2]+.5},name={"pipe","pipe-to-ground"}}[1] if not e then miss=miss+1 else local f=e.get_fluid_segment_fluid(1) if f and f.name~=t[3] then e.clear_fluid_segment_fluid(1) n=n+1 rcon.print("flushed "..f.name.." out of "..t[3].." at "..t[1]..","..t[2]) end end end rcon.print(n.." lines flushed, "..miss.." pipes missing")\n""")
