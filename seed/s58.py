"""Third robot-fed works, east of s54: engine units (blue packs, electric engines and flamethrower turrets all want them), pipes, flamethrower and laser turrets, magazines. s58.py [go]"""
import importlib, sys
import s54; from s54 import *
CELL.update({'engine-unit':({'steel-plate':20,'iron-gear-wheel':20,'pipe':40},12,4),'pipe':({'iron-plate':100},2,4),'flamethrower-turret':({'steel-plate':60,'iron-gear-wheel':30,'pipe':20,'engine-unit':10},2,2),
 'laser-turret':({'steel-plate':40,'electronic-circuit':44,'battery':24},2,2),'piercing-rounds-magazine':({'firearm-magazine':40,'copper-plate':50,'steel-plate':20},4,12),'firearm-magazine':({'iron-plate':100},2,4),'iron-gear-wheel':({'iron-plate':100},2,8)})
ORDER=['flamethrower-turret','laser-turret','pipe','firearm-magazine','piercing-rounds-magazine','engine-unit','iron-gear-wheel']
g=main(); P,C=stands(g); J=[k for k in ORDER for _ in range(CELL[k][1])]
L,n=cells(C,J,(378,36,424,88)); print(n,'of',len(J),L.clash[:3],L.bill())
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
