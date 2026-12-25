"""Makes a plan's mall goods before the plan is played: python tools/ahead.py sNN.plan ... (from the toolkit's folder).
Reads each 'request @18,28 / recipe / paste mk / when have' block and does the same by hand; stops when challenge/STOPAHEAD exists. Blocks it cannot make yet are left."""
import re,sys,subprocess,time,os
B=["--sim","--folder",".game/main"]
def fk(*a): return subprocess.run([sys.executable,"-m","fk",*a,*B],capture_output=True,text=True).stdout.strip()
def have(i):
    o=fk("game",f"local h=game.surfaces.nauvis.find_logistic_network_by_position({{18,48}},'player') rcon.print(h and h.get_item_count('{i}') or 0) local r=game.forces.player.recipes['{i}'] rcon.print(tostring(r and r.enabled))").split("\n")
    try: return int(o[0]),o[1].startswith("true")
    except Exception: return 0,False
for f in sys.argv[1:]:
    t=open("challenge/"+f).read()
    for m in re.finditer(r"request @18,28 requester-chest (.*)\n.*\n\s*recipe @19,31 (\S+) (\S+)\n(?:.*\n){4}\s*paste (out/mk_\S+) .*\n\s*when have (\S+) >= (\d+)",t):
        ask,mach,rec,lay,item,n=m.groups(); n=int(n); h,en=have(item)
        if h>=n or not en: print("skip",item,h,n,en,flush=True); continue
        if os.path.exists("challenge/STOPAHEAD"): sys.exit()
        fk("request","@18,28","requester-chest",*ask.split()); fk("decon","18,29,18,29"); time.sleep(1); fk("recipe","@19,31",mach,rec); time.sleep(.4)
        fk("paste","fast-inserter","@18,29","N","ghosts"); fk("paste","challenge/"+lay,"@0,0","ghosts"); time.sleep(1.5); fk("paste","fast-inserter","@18,29","N","ghosts")
        t0=time.time(); k=0
        while time.time()-t0<100:
            h,_=have(item)
            if h>=n or os.path.exists("challenge/STOPAHEAD"): break
            time.sleep(2)
        print(time.strftime("%H:%M:%S"),item,h,"/",n,flush=True)
