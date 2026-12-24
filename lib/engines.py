from cluster import *; from g import *; import mall
g=main()
import sys
if sys.argv[1]=='off':
    mall.request(g,(17,-40),{'iron-plate':20,'copper-plate':20,'electronic-circuit':20,'steel-plate':10,'battery':10,'electric-engine-unit':10,'flying-robot-frame':10,'advanced-circuit':10})
    mall.request(g,(31,-48),{'steel-plate':20,'battery':20,'electronic-circuit':40,'electric-engine-unit':10})
else:
    mall.request(g,(17,-40),{'iron-plate':20,'copper-plate':20,'electronic-circuit':20,'engine-unit':10,'steel-plate':10,'battery':10,'electric-engine-unit':10,'flying-robot-frame':10,'advanced-circuit':10})
    mall.request(g,(31,-48),{'steel-plate':20,'battery':20,'electronic-circuit':40,'engine-unit':20,'electric-engine-unit':10})
