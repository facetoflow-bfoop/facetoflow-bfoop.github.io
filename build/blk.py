import re
HJ=r'(?:\([一-龥ㆍ·, ]+\))?'
NUM=re.compile(r'(?<![제\d])\d[\d,\.]*(?:일|년|개월|주|시간|분의 ?\d+|퍼센트|만원|억원|천원|백만원|원|명|세|회|배|미터|제곱미터)(?:분의 ?\d+)?(?: ?(?:이내|이상|이하|미만|초과|전|후))?')
KEY=re.compile('|'.join([r'정당한 (?:사유|이유)',r'고의 또는 (?:중대한 )?과실',r'고의나 (?:중대한 )?과실',r'중대한 과실',r'지체 ?없이',r'즉시항고',r'직권(?=으로|에)',r'서면(?=으로)',r'(?:사실심의? )?변론종결시?',r'확정판결',r'불변기간',r'법률상 이익',r'공공복리',r'선의의 제3자',r'대항하지 못한다',r'추정한다',r'무효로 한다',r'취소할 수 있다',r'소멸시효',r'연대하여',r'공동으로']))
BAD=set('것 바 때 자 수 등 경우 결과 사항 내용 규정 다음 각호 각목 해당 이법 이영 그 이 전 후 중 및 또는 관한 대한 따른 위한 의한 본문 단서 전단 후단 제외 포함 적용 준용 이하 이상 같은 다른 모든 어느 하나 그밖 밖 기준 방법 절차 범위 정도 구분 종류 부분 목적 필요 상태 사실 행위 여부 이조 이항 이유 각각 때문 관계 대상 따라 다만 이때 여기 위 아래 그중 조 항 호 목 법 영 규칙 조문 법률 법령 대통령령 명 개 해 달 날 사업 사람 전부 일부 여성 기간 업무 원칙 조언 사용자 근로자 성명 주소 날짜 일자 서류 장소 시기 이익 시간 이외 자신 본인 동안 만큼'.split())
PT=re.compile(r'^(.+?)(을|를|으로|로|에게서|에게|에서|에|과|와|이나|이|가|의)$')
VB=re.compile(r'(하|되|있|없|받|같|다|않|르|따|위하|관하|대하|아니|하기|되기|함|됨|으|려|면|고|며|여|거나|도록|때문|까지|부터|마다|보다|만|도|었|았|였|되거|하거|이거|되었|하였|리|히|게|지)$')
DG=re.compile(r'(?:대통령령|[가-힣]{3,10}부령|대법원규칙)으로 정하는 (?!바|것|자)([가-힣]{2,10})')
NOUN=re.compile(r'(평가|허가|인가|국가|부가|추가|원가|증가|단가|시가|대가|지가|정가|물가|휴가|결과|효과|성과|초과|경과|부과|통과|합의|동의|협의|심의|결의|주의|명의|회의|이의|의의|거래사례|도로|진로|통로|나이|차이|사이|회사|제3자)$')
DEF=re.compile(r'^["“][^"”]{1,40}["”](?:\([^)]*\))?(?:이?란|이라 함은|은|는)\s')
MOD=re.compile(r'(적|의|한|된|할|인|적인|정하는|있는|없는)$')
def stem(w):
    h=re.match(r'^([가-힣ㆍ]{1,12}'+HJ+r')(.*)$',w)
    if not h:return None
    if '(' in h[1]:
        return (h[1],h[2]) if re.match(r'^(을|를|으로|로|에게|에서|에|과|와|이|가|의|은|는|,)',h[2]) else None
    if w.endswith(','):
        q=stem(w[:-1]) if not NOUN.search(w[:-1]) else None
        return q if q else ((w[:-1],',') if re.fullmatch('[가-힣ㆍ]{2,9}',w[:-1]) and not re.search('(고|며|여|나|면|은|는|서)$',w[:-1]) else None)
    if NOUN.search(w):return None
    m=PT.match(w)
    if not m or not re.fullmatch('[가-힣ㆍ]+',m[1]):return None
    return m[1],m[2]
def auto(x,mx=3):
    if len(x)<9:return []
    d=DEF.match(x);st=d.end() if d else 0;C=[]
    for m in NUM.finditer(x):C.append((m.start(),m.end(),6))
    for m in KEY.finditer(x):C.append((m.start(),m.end(),6))
    for m in DG.finditer(x):
        q=stem(m[1]);n=q[0] if q else m[1]
        if not VB.search(n) and n not in('방법','절차','기준','사항','경우'):C.append((m.start(),m.start(1)+len(n),5))
    L=[q.span() for q in re.finditer('「[^」]*」',x)]
    T=[(m.start(),m[0]) for m in re.finditer(r'\S+',x)]
    for i,(p,w) in enumerate(T):
        s=stem(w)
        if not s or any(f<=p<g for f,g in L):continue
        if i and T[i-1][1] in('호의','목의','항의','각'):continue
        n,j=s;hj='(' in n;base=n.split('(')[0]
        if not hj and (len(base)<2 or base in BAD or VB.search(base) or re.match(r'제\d',base)):continue
        if j=='의' and not hj:continue
        sc={'을':4,'를':4,'으로':3,'로':3,',':3,'에':2,'에게':3,'에서':2,'과':2,'와':2,'이':2,'가':2}.get(j,1)+(3 if hj else 0);a=p
        for k in(1,2):                       # 앞의 꾸밈말까지 묶기
            if i-k<0:break
            q,v=T[i-k]
            if q<st or not re.fullmatch(r'[가-힣ㆍ]+',v) or v in('이','그','해당','각','같은','다른','모든','다음','따른','관한','대한','의한','위한','말한','그러한','호의','목의','항의','중의','이상의','이하의','인한','분의','등의','인정하는','관하여') or (MOD.search(v) is None or len(v)<2) and not(k==2 and T[i-1][1] in('외의','밖의','간의')):break
            if len(v)>7 or VB.search(v[:-1]) and not v.endswith(('적','의')) :break
            a=q;sc+=1
            if v not in('외의','밖의','간의'):break
        e=p+len(n)
        if x.count(x[a:e])>1:sc-=3
        if e-a<=18:C.append((a,e,sc))
    cap=min(mx,max(1,round(len(x)/(14 if d else 24))));o=[];tot=0
    for a,e,sc in sorted(C,key=lambda c:(-c[2],c[0])):
        if a<st or any(a<f+2 and g<e+2 for g,f in o) or tot+e-a>max(len(x)*(.5 if d else .42),6) or any(x[g:f]==x[a:e] for g,f in o):continue
        if '(' in x[a:e] and ')' not in x[a:e]:continue
        if len(o)>=cap and not(sc==6 and len(o)<cap+2):continue
        o.append((a,e));tot+=e-a
    return [list(t) for t in sorted(o)]
if __name__=='__main__':
    import json
    def show(n,ids):
        q=[i['q'] for i in json.load(open('idx.json')) if i['n'].replace(' ','')==n][0]
        for a in json.load(open(f'd/l{q}.json'))['a']:
            if a['i'] in ids:
                print(f"\n{n} {a['i']} {a['t']}")
                for b in a['b']:
                    h=b['x'];
                    for s,e in reversed(auto(h)):h=h[:s]+'【'+h[s:e]+'】'+h[e:]
                    print('  '*b['v'],b['l'],h[:210])
    show('감정평가및감정평가사에관한법률',[2,3,10]);show('공익사업을위한토지등의취득및보상에관한법률',[20,23,67,85]);show('근로기준법',[23,26,60]);show('민법',[126,109,245,750]);show('소득세법',[4]);show('특허법',[29])
