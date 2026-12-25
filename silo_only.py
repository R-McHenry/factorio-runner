"""The rocket silo on its ground, between the two hands of the silo works: out/silo.fkp"""
import fac; from parts import *
s = Lay("silo", over=[]); s.add("rocket-silo", 54, -43, recipe="rocket-part"); s.save()
