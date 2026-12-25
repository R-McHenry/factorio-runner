from cluster import *; from g import *; import mall
g=main()
import sys
if sys.argv[1]=='off':
    mall.request(g,(17,-40),{'iron-plate':20,'copper-plate':20,'electronic-circuit':20,'steel-plate':10,'battery':10,'electric-engine-unit':10,'flying-robot-frame':10,'advanced-circuit':10})
    mall.request(g,(31,-48),{'steel-plate':20,'battery':20,'electronic-circuit':40,'electric-engine-unit':10})
elif sys.argv[1]=='on':
    mall.request(g,(17,-40),{'iron-plate':20,'copper-plate':20,'electronic-circuit':20,'engine-unit':10,'steel-plate':10,'battery':10,'electric-engine-unit':10,'flying-robot-frame':10,'advanced-circuit':10})
    mall.request(g,(31,-48),{'steel-plate':20,'battery':20,'electronic-circuit':40,'engine-unit':20,'electric-engine-unit':10})
if sys.argv[1]=='electric':      # electric engines only (crushers and collectors want 46), no frames
    mall.request(g,(17,-40),{'iron-plate':20,'copper-plate':20,'electronic-circuit':20,'engine-unit':10,'steel-plate':10,'advanced-circuit':10})
    mall.request(g,(31,-48),{'steel-plate':20,'electronic-circuit':40,'engine-unit':20})
if sys.argv[1]=='yellow':      # all frames to the yellow packs: no more robots are built
    mall.request(g,(17,-40),{'iron-plate':20,'copper-plate':20,'electronic-circuit':20,'engine-unit':10,'steel-plate':10,'battery':30,'electric-engine-unit':10,'advanced-circuit':10})
    mall.request(g,(31,-48),{'steel-plate':20,'battery':60,'electronic-circuit':40,'engine-unit':20,'electric-engine-unit':10})
if sys.argv[1]=='cargo':      # cargo robots from the spare frames, and a hundred frames asked for at a time by the yellow block
    mall.request(g,(17,-40),{'iron-plate':20,'copper-plate':20,'electronic-circuit':40,'engine-unit':10,'steel-plate':10,'battery':30,'electric-engine-unit':10,'advanced-circuit':40,'flying-robot-frame':20})
    mall.request(g,(165,-271),{'flying-robot-frame':100}); print(recipe(g,17,-43,'logistic-robot',50))
if sys.argv[1]=='blue':      # blue belts at a machine that has lubricant; electric engines are plenty
    mall.request(g,(31,-48),{'steel-plate':20,'battery':60,'electronic-circuit':40,'engine-unit':20,'electric-engine-unit':10,'fast-transport-belt':40,'iron-gear-wheel':300}); print(recipe(g,28,-48,'express-transport-belt',200))
if sys.argv[1]=='bluesplit':
    mall.request(g,(31,-48),{'steel-plate':20,'battery':60,'electronic-circuit':40,'engine-unit':20,'electric-engine-unit':10,'fast-splitter':3,'iron-gear-wheel':50,'advanced-circuit':40}); print(recipe(g,28,-48,'express-splitter',3))
if sys.argv[1]=='builders':      # building robots from the frames in stock (the machine at (17,-43) on construction-robot); 'yellow' takes the frames out of the chest again
    mall.request(g,(17,-40),{'iron-plate':20,'copper-plate':20,'electronic-circuit':60,'engine-unit':10,'steel-plate':10,'battery':30,'electric-engine-unit':10,'advanced-circuit':10,'flying-robot-frame':50}); print(recipe(g,17,-43,'construction-robot',400))
