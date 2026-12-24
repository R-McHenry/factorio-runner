"""dev.py FOLDER PAGE: put the genome as it is now into a running game's meristem and lay a page again (trying things out, not a run)"""
import sys, program
from g import G
from organs import *
g=G(sys.argv[1]); n=int(sys.argv[2])
pages,_=program.program()
print(g.genome(*program.STEM, encode(genome(pages))), g.lay(encode({"blueprint": pages[n-program.FIRST]["blueprint"]}), *program.STEM))
