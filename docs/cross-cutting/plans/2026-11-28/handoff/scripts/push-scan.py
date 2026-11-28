#!/usr/bin/env python3
"""push 전 검사: <저장소> <base> <가지> — 그 범위가 더하는 파일 이름과 더한 줄에서 비밀값 · 환경 파일 · 내부 주소의 꼴을 찾는다.
값은 찍지 않는다(종류 · 파일 · 줄 번호 · 가린 앞머리만). 걸린 것이 있으면 종료 코드 1."""
import re, subprocess, sys, os
repo, base, tip = sys.argv[1:4]
def git(*a): return subprocess.run(['git','-C',repo,*a],capture_output=True,text=True,errors='replace').stdout
real=[]
p=os.path.expanduser('~/.config/study-note-deploy/anthropic-api-key')
if os.path.exists(p): real.append(open(p).read().strip())
NAME=re.compile(r'(^|/)(\.env(\.(?!example$)[^/]*)?$|secrets?\.(md|txt|json|ya?ml)$|project-deploy-data/|id_rsa|id_ed25519|[^/]*\.pem$|[^/]*\.p12$|[^/]*\.key$|credentials[^/]*$)')
PAT=[('anthropic 키',re.compile(r'sk-ant-[A-Za-z0-9_-]{20,}')),('oauth 토큰',re.compile(r'sk-ant-oat[A-Za-z0-9_-]{10,}')),('github 토큰',re.compile(r'\b(ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{20,}')),('aws 키',re.compile(r'\bAKIA[0-9A-Z]{16}\b')),('개인 키',re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')),('slack 토큰',re.compile(r'\bxox[abprs]-[A-Za-z0-9-]{10,}')),('JWT',re.compile(r'\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}')),
     ('사설 IP',re.compile(r'\b(192\.168\.\d{1,3}\.\d{1,3}|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b(?!/)')),
     ('값이 든 비밀 변수',re.compile(r'(?i)\b[A-Z0-9_]*(SECRET|PASSWORD|PASSWD|TOKEN|API_KEY|PRIVATE_KEY|WEBHOOK)[A-Z0-9_]*\s*[=:]\s*["\']?(?!\$\{|<|change|example|your|dummy|test|fake|placeholder|set-in-env|xxx|\*|null|none|""|\'\'|\s|$)[A-Za-z0-9+/_\-]{16,}')),
     ('웹훅 주소',re.compile(r'https://(hooks\.slack\.com/services|discord(app)?\.com/api/webhooks)/[A-Za-z0-9/_-]{20,}')),
     ('개인 경로',re.compile(r'/home/jun\b'))]
hits=[]
names=git('diff','--name-only','--diff-filter=AMR',f'{base}...{tip}').split('\n')
for n in names:
    if n and NAME.search(n): hits.append(('환경 · 비밀 파일',n,0,''))
cur=None; ln=0
for line in git('diff','-U0',f'{base}...{tip}').split('\n'):
    if line.startswith('+++ b/'): cur=line[6:]; continue
    m=re.match(r'@@ -\S+ \+(\d+)',line)
    if m: ln=int(m.group(1))-1; continue
    if line.startswith('+') and not line.startswith('+++'):
        ln+=1; body=line[1:]
        for r in real:
            if r and r in body: hits.append(('실제 API 키의 값',cur,ln,''))
        for kind,rx in PAT:
            mm=rx.search(body)
            if mm and kind=='값이 든 비밀 변수':
                rhs=re.search(r"""[=:]\s*["']?([^"'\s,;)]+)""",mm.group(0))
                # 값이 아니라 이름(환경 변수의 이름 · 머리글의 이름)을 가리키는 상수는 건너뛴다
                if rhs and re.fullmatch(r'[A-Z][A-Z0-9_]+|X-[A-Za-z][A-Za-z-]+',rhs.group(1)): mm=None
            if mm:
                s=mm.group(0); hits.append((kind,cur,ln,s[:14]+'…' if kind not in('사설 IP','개인 경로') else s))
print(f'{os.path.basename(repo)} {base}...{tip}: 파일 {len([n for n in names if n])} · 걸린 것 {len(hits)}')
import collections
g=collections.defaultdict(list)
for kind,f,ln,s in hits: g[(kind,s)].append(f)
# 문서용 · 시험용으로 정해 둔 값은 "예시"로 가른다(사람이 한 번 본 목록)
BENIGN=re.compile(r'^(10\.0\.\d+\.\d+|10\.1\.\d+\.\d+|172\.(1[6-9]|2\d|3[01])\.0\.\d+|192\.168\.(0|1)\.\d+)$')
bad=0
for (kind,s),fs in sorted(g.items()):
    files=sorted(set(fs)); test_only=all(re.search(r'(_test\.|/tests?/|\.test\.|Test\.kt$|/test/|fixtures?/|README|\.md$|\.example$)',f) for f in files)
    mark='예시(시험 · 문서의 값)' if (kind=='사설 IP' and BENIGN.match(s)) or (kind=='값이 든 비밀 변수' and test_only) else '**확인 필요**'
    if mark.startswith('**'): bad+=1
    print('  ',mark,'|',kind,'|',s,'|',len(fs),'곳 |',', '.join(files[:4])+(' …' if len(files)>4 else ''))
print('확인 필요',bad)
sys.exit(1 if bad else 0)
