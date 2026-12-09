import re,os,sys
def slug(h):
    h=h.strip().lower()
    h=re.sub(r'[^\w\- ]','',h)
    return h.replace(' ','-')
def anchors(path):
    return {slug(m.group(1)) for m in re.finditer(r'^#+ (.+)$',open(path,encoding='utf-8').read(),re.M)}
bad=0
for f in sys.argv[1:]:
    txt=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\]\(([^)\s]+)\)',txt):
        u=m.group(1)
        if u.startswith('http'): continue
        path,_,frag=u.partition('#')
        tgt=os.path.normpath(os.path.join(os.path.dirname(f),path)) if path else f
        if not os.path.exists(tgt): print(f,'MISSING',u); bad+=1; continue
        if frag and tgt.endswith('.md') and frag not in anchors(tgt): print(f,'BAD ANCHOR',u); bad+=1
print('bad',bad)
