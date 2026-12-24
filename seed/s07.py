from cluster import *; from g import *
g = main()
L=Layout(); L.at('medium-electric-pole', 5, 43); print(L.paste(g)); run(g,.3); print(autowire(g))
print(recipe(g, 1, 28, 'automation-science-pack', 10))
run(g,1.2); print(recipe(g, 1, 28, 'iron-gear-wheel', 60)); run(g, 2); print(stock(g))
