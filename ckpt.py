"""the last N checkpoints of the real game with their game hours: python3 ckpt.py [N] ; ckpt.py NAME SAVE copies one to a save"""
import json,glob,os,sys,time,shutil
C="../.game/main/checkpoints/";S="../.game/main/planner/write/saves/"
if len(sys.argv)>2: shutil.copy(S+sys.argv[1]+".zip",S+sys.argv[2]+".zip"); print("copied")
else:
    for f in sorted(glob.glob(C+"play-*.json"),key=os.path.getmtime)[-int((sys.argv+[8])[1]):]: print(time.strftime("%T",time.gmtime(os.path.getmtime(f))),os.path.basename(f)[:-5],round(json.load(open(f))["tick"]/216000,2))
