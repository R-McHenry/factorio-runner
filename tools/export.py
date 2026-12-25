"""export.py: every genome as a blueprint string -> designs/books/NAME.txt, to put into a deployer by hand or with remote.call('seed','import',x,y,text)"""
import os
from cells import *
import lattice, flood, prospect, tissue, sierpinski, rivals, platform_raft, organs, program, nomad, solar, seeker, outpost
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "designs", "books")
os.makedirs(D, exist_ok=True)
books = {
    "lattice": (book([lattice.cell().page("territory")], "lattice"), "a roboport cell that copies itself to every free, dry side"),
    "flood": (book([flood.tile(i).page(flood.SIDES[i][0]) for i in range(4)], "flood"), "a mining tile of four drills that covers a patch"),
    "nomad": (book([nomad.tile(i).page(flood.SIDES[i][0]) for i in range(4)], "nomad"), "the same tile with a fifth brain that takes it down when its ore is gone"),
    "solar": (book([solar.cell()[0].page("solar", (0, 0))], "solar"), "a field of panels and accumulators that copies itself while its batteries stand low"),
    "seeker": (book([seeker.piece(h).page(h) for h in "enws"], "seeker"), "a belt that feels its way east round water and buildings"),
    "outpost": (outpost.genome(), "the same with its belts turned home: at rich ore it plants drills and the ore rides back"),
    "prospector": (prospect.genome(), "the lattice that also finds ore and plants the flood"),
    "tissue": (tissue.genome()[0], "a cell whose plots become furnaces, steel, a mall or laboratories by what is short; needs requester chests"),
    "rule90": (book([sierpinski.raft(k).page("child " + k) for k in sierpinski.KIDS], "rule 90"), "Sierpinski's triangle on a platform"),
    "rivals": (book([rivals.raft(kind, k).page(f"{kind[0]} {k}") for kind in rivals.KINDS for k in rivals.SIDES], "two kinds"), "pages 1-4 the greedy raft, 5-8 the careful one"),
    "main-run": (organs.genome(program.program()[0]), "the genome of the main run: cells, tape, lap, territory; bound to the places of the standard map"),
}
lines = ["# Genomes", "", "Blueprint books for the mod `recursive-seed`. The first page is the cell a player lays by hand (its ghosts, or built); then the book goes",
         "into one empty deployer of it, and the rest follows by the red wire.", "", "| book | pages | characters | what |", "|---|---|---|---|"]
for n, (b, what) in books.items():
    s = encode(b)
    open(os.path.join(D, n + ".txt"), "w").write(s + "\n")
    lines.append(f"| `{n}.txt` | {len(b['blueprint_book']['blueprints'])} | {len(s)} | {what} |")
open(os.path.join(D, "README.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines[5:]))
