import re,sys,os
def slug(h):
    h=h.strip().lower()
    h=re.sub(r'[`*_]','',h)
    h=re.sub(r'[^\w\- ]','',h)
    return h.replace(' ','-')
def anchors(path):
    out=set()
    for l in open(path,encoding='utf-8'):
        m=re.match(r'#+\s+(.*)',l)
        if m: out.add(slug(m.group(1)))
    return out
bad=0;n=0
for f in sys.argv[1:]:
    txt=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\]\(([^)\s]+)\)',txt):
        t=m.group(1)
        if t.startswith('http'): continue
        n+=1
        path,_,frag=t.partition('#')
        tgt=os.path.normpath(os.path.join(os.path.dirname(f),path)) if path else f
        ok=os.path.exists(tgt)
        if ok and frag and tgt.endswith('.md'): ok=frag in anchors(tgt)
        print(('OK  ' if ok else 'BAD ')+f+' -> '+t); bad+=not ok
print(f'{n} relative links checked, {bad} broken')
