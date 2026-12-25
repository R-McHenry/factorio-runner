"""New builders go by belt from their maker's chest into the port at (97,30): no builder is needed to put a builder to work.
(At 50 h every builder of home was dead and 85 new ones lay in the chest; the spidertron's own robots laid this.)"""
from gen import *
if __name__=="__main__":
    l=L("botline"); l.add("transport-belt",84,22,"N"); l.add("transport-belt",84,21,"E"); l.belt((85,21),(92,21)); l.belt((93,21),(93,28))
    l.hand(84,23,"S",kind="fast-inserter"); l.hand(94,28,"W",kind="fast-inserter"); l.save()
