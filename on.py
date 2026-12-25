"""One more short stretch: python on.py FROM_SAVE NEW_NAME TURNS. Runs the loop of boot98 from a save; if the base still stands, writes the state into NOTES.md and commits."""
import re,subprocess,sys,os
a,b,n=sys.argv[1:4]; R='/home/runner/factorio-toolkit'
src=re.sub(r"'b98(n|a)?'",lambda m:f"'{b}{m.group(1) or ''}'",open('boot98.py').read()); open(f'/tmp/{b}.py','w').write(src)
subprocess.run([sys.executable,'-m','fk','sim','load',a,'--folder','.game/main'],cwd=R,check=True,stdout=subprocess.DEVNULL)
try: t=subprocess.run([sys.executable,'-u',f'/tmp/{b}.py'],env={**os.environ,'TURNS':n,'PYTHONPATH':os.getcwd()},capture_output=True,text=True,timeout=50).stdout
except subprocess.TimeoutExpired as e: t=(e.stdout or b'').decode()
rows=re.findall(r"\[(\S+) \|[^\]]*\] (\d+) min.*?gone (\d+) (\{.*?\}) (\{.*?\}) silo (\d+) guns (\d+)",t)
saved=set(re.findall(rf"saved ({b}n\d+)",t)); rows=[r for r in rows if f'{b}n{r[1]}' in saved and r[5]=='1']
if 'LOST' in t or not rows: print('NOT KEPT',t[-600:]); raise SystemExit
c,k,m,q,st,_,gu=rows[-1]; q=eval(q); st=eval(st)
s=open('NOTES.md').read(); i=s.index('**',s.index('## Where the run ends')); j=s.index('Standing there:',i)
s=s[:i]+f"**{c} of game time (save {b}n{k}, scripts to `boot98`, then `on.py`).** Head of the queue: {(q['q'] or ['nothing'])[0]} at {q['p']:.0%}. "+s[j:]
s=re.sub(r"\d+ gun turrets,",gu+" gun turrets,",s,count=1); s=re.sub(r"in store [\d,]+ iron plates and \d+ magazines",f"in store {st['iron-plate']} iron plates and {st['firearm-magazine']} magazines",s,count=1)
open('NOTES.md','w').write(s); print(c,f'{b}n{k}','gone',m,'guns',gu,q,st)
subprocess.run(['git','add','-A']); subprocess.run(['git','commit','-qm',f'The run stands at {c} ({b}n{k})\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>'])
