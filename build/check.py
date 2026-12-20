import json,re
D=json.load(open('law.json'));raw=open('law.md').read()
C='①②③④⑤⑥⑦⑧⑨⑩'
bad=[];n=0
nz=lambda t:re.sub(r'\s|\\|\*|<(?:개정|신설)[^>]*>','',t)
R=nz(raw)
for a in D:
    if a['t']=='(삭제)':continue
    cur=[b for b in a['b'] if not b.get('f')];src=' '.join(b['l']+b['x'] for b in cur);i=a['i']
    for b in a['b']:
        n+=1
        if nz(b['x']) not in R:bad.append((i,'원문 불일치',b['x'][:40]))
        for s,e in b['k']:
            n+=1
            if not b['x'][s:e].strip():bad.append((i,'빈칸 오류',''))
    S=src.replace(' ','')
    for kind,L in(('한줄',[a['y']]),('설명',a['g']),('요약',a['m'])):
        for t in L:
            n+=1
            u=re.sub(r'^[①-⑩](~[①-⑩])?|^\d호','',t)
            for x in re.findall(r'제\d+조(?:제\d+항)?',u):
                k=int(re.search(r'\d+',x)[0])
                if x not in S and not(x.startswith(f'제{i}조')):bad.append((i,kind+': 원문에 없는 조문 '+x,t))
            for x in re.findall(r'\d+(?:일|년|개월)',u):
                if x not in S:bad.append((i,kind+': 원문에 없는 숫자 '+x,t))
    ps=[b['l'] for b in cur if b['l'] and b['l'] in C];ms=''.join(a['m'])
    for x in re.findall(r'([①-⑩])~([①-⑩])',ms):ms+=C[C.index(x[0]):C.index(x[1])+1]
    miss=[p for p in ps if p not in ms]
    if miss:bad.append((i,'요약에 빠진 항',''.join(miss)))
    extra=[c for c in C if c in ''.join(a['m']) and c not in ps]
    if extra and ps:bad.append((i,'원문에 없는 항 번호',''.join(extra)))
    if not ps and any(c in ''.join(a['m']) for c in C):bad.append((i,'항이 없는 조문인데 항 번호 있음',a['m'][0][:40]))
    ho=sum(b['v']==1 for b in cur)
    for x in re.findall(r'(\d+)호',ms):
        if int(x)>ho:bad.append((i,'호 번호 초과',x))
print('검사',n,'건, 걸린 것',len(bad))
for b in bad:print(b)
