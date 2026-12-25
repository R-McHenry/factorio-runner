"""Speed modules by robots, four machines (drills, crackers, engine machines). s62.py [go]"""
import importlib, sys
import s54; from s54 import *
CELL.update({"speed-module":({"advanced-circuit":20,"electronic-circuit":20},4,4),"military-science-pack":({"piercing-rounds-magazine":10,"grenade":10,"stone-wall":20},2,4),"grenade":({"iron-plate":50,"coal":100},2,2),"stone-wall":({"stone-brick":50},1,2),'engine-unit':({'steel-plate':20,'iron-gear-wheel':20,'pipe':40},12,4),'pipe':({'iron-plate':100},2,4),'flamethrower-turret':({'steel-plate':60,'iron-gear-wheel':30,'pipe':20,'engine-unit':10},2,2),
 'laser-turret':({'steel-plate':40,'electronic-circuit':44,'battery':24},2,2),'piercing-rounds-magazine':({'firearm-magazine':40,'copper-plate':50,'steel-plate':20},4,12),'firearm-magazine':({'iron-plate':100},2,4),'iron-gear-wheel':({'iron-plate':100},2,8)})
ORDER=[]
g=main(); P,C=stands(g); J=["speed-module"]*4
L,n=cells(C,J,(378,36,424,88)); print(n,'of',len(J),L.clash[:3],L.bill())
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
