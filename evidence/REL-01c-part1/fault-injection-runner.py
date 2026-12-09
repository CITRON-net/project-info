import subprocess, sys, json, shutil, os
ROOT='/home/user/website_ide/packages/c23-compat'
env=dict(os.environ, PATH='/tmp/node-v26.14.0-linux-x64/bin:'+os.environ['PATH'])
faults=json.load(open(sys.argv[1]))
results=[]
for f in faults:
    path=os.path.join(ROOT,f['file']); unit=f['unit']
    orig=open(path).read()
    assert orig.count(f['old'])==1, f
    open(path,'w').write(orig.replace(f['old'],f['new']))
    try:
        out={}
        t=subprocess.run(['node','/tmp/exp/unit.ts',f'units/{unit}/test.c','c23','-lc-printscan-long-double'],cwd=ROOT,env=env,capture_output=True,text=True,stdin=subprocess.DEVNULL)
        exp=open(f'{ROOT}/units/{unit}/test.expected.txt').read().splitlines()
        got=t.stdout.splitlines()
        built='BUILD FAILED' not in t.stdout
        diff=sum(1 for a,b in zip(exp,got) if a!=b)+abs(len(exp)-len(got))
        fails=[l for l in got if l.startswith('FAIL')]
        out['B']=('build error' if not built else f'{diff} lines differ, {len(fails)} FAIL lines')
        out['B_first']=(fails[0] if fails else next((g for a,g in zip(exp,got) if a!=g),t.stdout[:300]))[:200]
        if not os.path.exists(f'{ROOT}/units/{unit}/crosscheck.c'):
            out['C']='no crosscheck'
            raise StopIteration
        c=subprocess.run(['node','/tmp/exp/unit.ts',f'units/{unit}/crosscheck.c','c23','-lc-printscan-long-double'],cwd=ROOT,env=env,capture_output=True,text=True)
        nat=open(f'/tmp/exp/faults/{unit}.native.txt').read().splitlines()
        cg=c.stdout.splitlines()
        cd=sum(1 for a,b in zip(nat,cg) if a!=b)+abs(len(nat)-len(cg))
        out['C']=('build error' if 'BUILD FAILED' in c.stdout else f'{cd} of {len(nat)} lines differ')
        if f.get('vitest'):
            v=subprocess.run(['pnpm','exec','vitest','run'],cwd=ROOT,env=env,capture_output=True,text=True)
            out['vitest']='fails' if v.returncode else 'passes'
            out['vitest_detail']=[l for l in v.stdout.splitlines() if 'FAIL' in l or '×' in l][:3]
        if f.get('check'):
            k=subprocess.run(['node','scripts/check.ts'],cwd=ROOT,env=env,capture_output=True,text=True)
            out['check']=[l for l in k.stderr.splitlines() if l.startswith('FAIL')][:4]
    except StopIteration:
        pass
    finally:
        open(path,'w').write(orig)
    results.append({'fault':f['name'],**out})
    print(json.dumps(results[-1]),flush=True)
json.dump(results,open(sys.argv[2],'w'),indent=1)
