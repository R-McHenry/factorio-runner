cd /home/runner/factorio-toolkit; python - "$@" <<'P'
import sys; sys.path[:0]=['challenge/lib','.']
from g import *
g=main(); a=sys.argv[1:]; w=[x for x in a if '=' not in x]; kv=dict(x.split('=') for x in a if '=' in x)
src=open('fk/library/platform.lua').read()
lua="local ARGS={words={%s},kv={%s}} "%(','.join(f"'{x}'" for x in w),','.join(f"['{k}']='{v}'" for k,v in kv.items()))+src
print(g.lua(lua))
P
