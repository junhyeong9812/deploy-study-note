#!/usr/bin/env python3
"""env-add.py — 서버의 .env 에 **없는 변수만** 더한다(있는 값은 건드리지 않는다). 값은 화면 · 인자에 나오지 않는다(ssh 의 표준 입력으로만).
쓰기 전에 서버의 ~/backup/ 에 그 .env 의 사본(600)을 남기고, 끝에 권한을 600 으로 맞춘다. 새로 만든 값은 시크릿 대장에 적는다."""
import json, os, secrets, shlex, subprocess, sys, datetime
ROOT='/home/jun/project/deploy-study-note'; KEY=f'{ROOT}/project-deploy-data/ssh/homelab-key.pem'; LEDGER=f'{ROOT}/docs/secrets.md'
STORE=os.path.expanduser('~/.config/study-note-deploy/generated-secrets.json')   # 600 — 같은 값을 여러 서버에 넣기 위한 로컬 보관(대장과 같은 값)
plan=json.load(open(sys.argv[1]))
store=json.load(open(STORE)) if os.path.exists(STORE) else {}
def value(spec):
    if 'gen' in spec:
        k=spec['gen']
        if k not in store: store[k]=secrets.token_hex(spec.get('bytes',32))
        return store[k]
    if 'file' in spec: return open(os.path.expanduser(spec['file'])).read().strip()
    return spec['value']
ts=datetime.datetime.now().strftime('%Y%m%d-%H%M%S'); added=[]
REMOTE=r'''
import sys, os, json, shutil
path=os.path.expanduser(sys.argv[1]); ts=sys.argv[2]; items=json.load(sys.stdin)
os.makedirs(os.path.dirname(path),exist_ok=True)
bk=os.path.expanduser('~/backup'); os.makedirs(bk,exist_ok=True); os.chmod(bk,0o700)
old=open(path).read() if os.path.exists(path) else ''
if old:
    b=os.path.join(bk, path.strip('/').replace('/','_')+'.'+ts); shutil.copy2(path,b); os.chmod(b,0o600)
have={l.split('=',1)[0] for l in old.splitlines() if l and not l.startswith('#') and '=' in l}
empty={l.split('=',1)[0] for l in old.splitlines() if l and not l.startswith('#') and '=' in l and l.split('=',1)[1].strip()==''}
out=old if old.endswith('\n') or not old else old+'\n'; done=[]; kept=[]
lines=out.splitlines()
for k,v in items:
    if k in have and k not in empty: kept.append(k); continue
    if k in empty:
        lines=[(k+'='+v) if (l.split('=',1)[0]==k and not l.startswith('#')) else l for l in lines]; done.append(k+'(빈 값을 채움)')
    else:
        lines.append(k+'='+v); done.append(k)
tmp=path+'.tmp'; open(tmp,'w').write('\n'.join(lines)+'\n'); os.chmod(tmp,0o600); os.replace(tmp,path)
print(json.dumps({'added':done,'kept':kept,'count':sum(1 for l in lines if l and not l.startswith('#') and '=' in l),'mode':oct(os.stat(path).st_mode&0o777)}))
'''
for t in plan['targets']:
    items=[[k,value(s)] for k,s in t['vars'].items()]
    p=subprocess.run(['ssh','-i',KEY,'-o','BatchMode=yes',f"jun@{t['host']}",'python3 -c '+shlex.quote(REMOTE)+' '+shlex.quote(t['path'])+' '+ts],input=json.dumps(items),capture_output=True,text=True)
    if p.returncode!=0: print('실패',t['host'],t['path'],p.stderr[-300:]); sys.exit(1)
    r=json.loads(p.stdout); print(f"{t['host']} {t['path']}: 더함 {r['added']} · 그대로 둠 {r['kept']} · 변수 {r['count']}개 · 권한 {r['mode']}")
    for k,s in t['vars'].items():
        if any(a.split('(')[0]==k for a in r['added']): added.append((k,value(s),t['host'],t['path'],s))
os.makedirs(os.path.dirname(STORE),exist_ok=True); open(STORE,'w').write(json.dumps(store,indent=1)); os.chmod(STORE,0o600)
if added:
    sec=[f"\n## {plan['title']} ({datetime.date.today()} 추가 — env-add.py)\n","| 이름 | 값 | 사용처 | 비고 |","|---|---|---|---|"]
    seen={}
    for k,v,h,p,s in added: seen.setdefault((k,v),[]).append(f"{h} `{p}`")
    for (k,v),w in seen.items(): sec.append(f"| {k} | `{v}` | {' · '.join(w)} | {'무작위(같은 값을 쓰는 곳끼리 맞춤)' if any(x[0]==k and 'gen' in x[4] for x in added) else '설정'} |")
    open(LEDGER,'a').write('\n'.join(sec)+'\n')
    print(f'대장에 {len(seen)}줄을 더함')
