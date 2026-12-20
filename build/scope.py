# 시험별 출제범위: 범위 밖 조문은 안 보이게 (감정평가사 1차 민법 총칙·물권, 공간정보관리법 지적)
import json
SC={'감정평가사':{'민법':{'n':[[1,372]]},'공간정보의 구축 및 관리 등에 관한 법률':{'c':['제1장 총칙','제3장 지적(地籍)']}}}
def ok(a,r):
    if 'n' in r:
        k=a['i']%10000
        if not any(x<=k<=y for x,y in r['n']):return False
    if 'c' in r and a['c'] not in r['c']:return False
    return True
def run(s,idx):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
    out={}
    for ex,m in SC.items():
        out[ex]={}
        for n,rg in m.items():
            x=[x for x in idx if x['n']==n][0]
            A=json.load(open(f"d/lc{x['l']}.json"))[str(x['q'])]['a']
            live=[a for a in A if a['t']!='(삭제)' and a['b']]
            c=sum(ok(a,rg) for a in live);assert c>0,(ex,n)
            out[ex][n]={**rg,'cnt':c}
    j=s.index('function lawsV0');s=s[:j]+'const SCP='+json.dumps(out,ensure_ascii=False)+';const inS=(a,r)=>(!r.n||r.n.some(([x,y])=>a.i%10000>=x&&a.i%10000<=y))&&(!r.c||r.c.includes(a.c)),sx=x=>{const r=(SCP[G.ex]||{})[x.n];return r?{...x,c:r.cnt}:x};\n'+s[j:]
    k='l.map(n=>{const x=IDX.find(x=>x.n==n)';s=s.replace(k,'l.map(n=>{const x=sx(IDX.find(x=>x.n==n))')
    r('const row=n=>{const x=IDX.find(x=>x.n==n)','const row=n=>{const x=sx(IDX.find(x=>x.n==n))')
    r('D=j.a;','D=j.a;{const r=(SCP[G.ex]||{})[n];if(r)D=D.filter(a=>inS(a,r))}')
    return s
