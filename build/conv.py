import zipfile,re,json,os,shutil,collections
from blk import auto
import xml.etree.ElementTree as ET
_z=[zipfile.ZipFile(os.path.join(os.environ.get('LAW_API','/home/claude/api'),f)) for f in('law_data.zip','law_data2.zip')]
class Z:
    def read(s,n):
        for q in _z:
            if n in q.namelist():return q.read(n)
z=Z();N=[n for q in _z for n in q.namelist() if n.endswith('.xml') and not n.startswith('행정규칙')]
nz=lambda s:re.sub(r'[\sㆍ·]','',s)
BOX=re.compile('[┌├└│┏┃]')
def clean(x):
    x=x or '';img='<img' in x
    x=re.sub(r'<img[^>]*>(\s*</img>)?','',x)
    x=re.sub(r'\s*<(?:개정|신설|삭제|전문개정|단서|본문)?[^<>가-힣]*(?:개정|신설|삭제)?[^<>]{0,400}\d{4}\.\s?\d{1,2}\.\s?\d{1,2}[^<>]*>','',x)
    if BOX.search(x):return x.strip('\n').rstrip(),1
    x=re.sub(r'\s+',' ',x).strip()
    if img:x+=' [수식·그림은 법제처 원문에서 확인]'
    return x,0
def aid(n,g):
    f=lambda v:int((re.findall(r'\d+',str(v or 0)) or [0])[0])
    return f(n)+f(g)*10000
KW=re.compile('|'.join([r'\d[\d,]*(?:일|년|개월|주|시간|분의 ?\d+|퍼센트|만원|억원|천원|원|명|세|회|배|미터|제곱미터)(?: ?(?:이내|이상|이하|미만|초과|전|후))?',r'정당한 (?:사유|이유)',r'고의 또는 (?:중대한 )?과실',r'중대한 과실',r'지체 ?없이',r'즉시항고',r'직권으로',r'서면으로',r'(?:사실심의? )?변론종결시?',r'확정판결',r'불변기간',r'법률상 이익',r'공공복리',r'선의의 제3자',r'제3자',r'대항하지 못한다',r'추정한다',r'무효로 한다',r'취소할 수 있다',r'소멸시효',r'(?:연대|공동)하여',
 r'대통령령',r'대법원규칙',r'(?:국토교통부|고용노동부|기획재정부|재정경제부|행정안전부|법무부|보건복지부|산업통상자원부|산업통상부|과학기술정보통신부|기후에너지환경부)령',r'[가-힣]{2,10}부장관',r'(?:관세청장|국세청장|지식재산처장|특허청장|세무서장|세관장|중앙노동위원회|노동위원회|지방노동위원회|중앙토지수용위원회|토지수용위원회|이사회|주주총회|사원총회|가정법원|대법원|국회|헌법재판소)',
 r'동의(?=를|가|없이)',r'승인(?=을|이)',r'허가(?=를|가)',r'인가(?=를|가)',r'신고(?=하|를)',r'등기(?=하|를|함)',r'공고(?=하|를)',r'통지(?=하|를)',r'청문(?=을)',r'(?<=")[^"]{2,20}(?="(?:이|란|라|은|는))',r'(?<=“)[^”]{2,20}(?=”)']))
def blanks(x,mx):
    o=[];tot=0
    for m in KW.finditer(x):
        s,e=m.span()
        if (o and s<o[-1][1]+4) or tot+e-s>len(x)*.35 or any(x[a:b]==m[0] for a,b in o):continue
        o.append([s,e]);tot+=e-s
        if len(o)>=mx:break
    return o
STOP=re.compile('^(다음|각호|규정|경우|해당|그밖|이법|이조|전항|본법|관하여|대하여|사항|적용|준용|이하|때에)')
def fallback(x):
    o=[]
    for m in re.finditer(r'(?<![가-힣])[가-힣]{3,9}(?=(?:을|를|이|가|은|는|의|에게|에|로|으로|과|와)(?:[ .,]|$))',x):
        if STOP.match(m[0]) or any(x[a:b]==m[0] for a,b in o) or (o and m.start()<o[-1][1]+6):continue
        o.append(list(m.span()))
        if len(o)==2:break
    return o
def parse(f):
    r=ET.fromstring(z.read(f));nm=r.findtext('기본정보/법령명_한글');A=[];H={'편':'','장':'','절':'','관':''}
    for u in r.iter('조문단위'):
        head=re.sub(r'\s+',' ',clean(u.findtext('조문내용'))[0]).strip()
        if u.findtext('조문여부')!='조문':
            m=re.match(r'제\s*(\d+)\s*(편|장|절|관|관)(의\s?\d+)?\s*(.*)',head)
            if m:
                k=m[2];H[k]=f'제{m[1]}{k}{(m[3] or "").replace(" ","")} {m[4]}'.strip()
                for q in '편장절관'['편장절관'.index(k)+1:]:H[q]=''
            continue
        n,g=u.findtext('조문번호'),u.findtext('조문가지번호');t=re.sub(r'\s+',' ',u.findtext('조문제목') or '').strip()
        raw,pre=clean(u.findtext('조문내용'));body=re.sub(r'^\s*제\d+조(?:의\d+)?\s*(?:\([^()]*(?:\([^()]*\)[^()]*)*\))?\s*','',raw,count=1)
        if t and body.startswith(')'):body=body[1:].strip()
        B=[]
        if body.strip():B.append({'l':'','v':0,'x':body.strip(),**({'p':1} if pre else {})})
        dele=re.match(r'삭제|제\d+조(의\d+)?$',body.strip()) and not u.findall('항/호') or not body.strip() and not u.findall('항')
        for h in u.findall('항'):
            l=(h.findtext('항번호') or '').strip();x,p=clean(h.findtext('항내용'))
            if l and x.startswith(l):x=x[len(l):].strip()
            if x or l:B.append({'l':l,'v':0,'x':x,**({'p':1} if p else {})})
            for ho in h.findall('호'):
                l=(ho.findtext('호번호') or '').strip();hg=ho.findtext('호가지번호');x,p=clean(ho.findtext('호내용'))
                x=re.sub(r'^\s*\d+(?:의\d+)?\.\s*','',x,count=1)
                if hg:l=l.rstrip('.')+'의'+hg+'.'
                B.append({'l':l,'v':1,'x':x,**({'p':1} if p else {})})
                for mo in ho.findall('목'):
                    l=(mo.findtext('목번호') or '').strip();x,p=clean(mo.findtext('목내용'));x=re.sub(r'^\s*[가-힣]\.\s*','',x,count=1);B.append({'l':l,'v':2,'x':x,**({'p':1} if p else {})})
        if len(B)>1 and not B[0]['l'] and B[0]['x']=='':B.pop(0)
        if not t:
            x0=' '.join(b['x'] for b in B);t='(삭제)' if dele else (x0[:22].rsplit(' ',1)[0]+'…' if len(x0)>22 else x0 or '제목 없음')
        elif dele:t='(삭제)'
        p,c,s=H['편'],H['장'],H['절']
        if H['관']:s=(s+' > ' if s else '')+H['관']
        if not c:c,p2=(p or '본문'),p
        A.append({'i':aid(n,g),'p':p,'c':c,'s':s,'t':t,'b':B,'r':0})
    return nm,r.findtext('기본정보/시행일자'),r.findtext('기본정보/공포번호'),r.findtext('기본정보/법종구분'),A
P={}
for f in N:
    if '위임' in f:continue
    x=parse(f);P[nz(x[0])]=x
def rule(f):
    r=ET.fromstring(z.read(f));g=lambda k:r.findtext('행정규칙기본정보/'+k);T=r.findtext('조문내용').replace('\u3000','').replace('5. 자동가치산정모형 사용 윤리','5 자동가치산정모형 사용 윤리')
    A=[];p=c='';path={};cur=None;lost=[]
    for l in T.split('\n'):
        l=l.strip()
        if not l:continue
        if l.startswith('<img'):
            cur['b'][-1]['x']+=' [수식·그림은 법제처 원문에서 확인]';continue
        if l=='</img>':continue
        m=re.match(r'(\d{3}) +(\S.*)$',l)
        if m:
            if m[1].endswith('00'):p=l
            c=l;path={};cur={'n':m[1],'t':m[2],'p':p,'c':c,'s':'','b':[]};A.append(cur);continue
        m=re.match(r'(\d+(?:\.\d+)*) +(\S.*)$',l)
        if m and len(l)<70 and not l.endswith('.'):
            lv=m[1].count('.')+1;path={k:v for k,v in path.items() if k<lv};s=' > '.join(path[k] for k in sorted(path)[:2]);path[lv]=re.sub(' +',' ',l)
            cur={'n':c[:3]+'-'+m[1],'t':re.sub(' +',' ',m[2]),'p':p,'c':c,'s':s,'b':[]};A.append(cur);continue
        l=re.sub(r'\s+',' ',l)
        for q,v in((r'([①-⑳])\s*',0),(r'(\d+(?:의\d+)?\.)\s*',1),(r'([가-힣]\.)\s*',2)):
            m=re.match(q,l)
            if m:cur['b'].append({'l':m[1],'v':v,'x':l[m.end():]});break
        else:
            if cur['b']:lost.append((cur['n'],l[:60]))
            cur['b'].append({'l':'','v':0,'x':l})
    B=[a for a in A if a['b']]
    for i,a in enumerate(B,1):a['i']=i;a['r']=0
    nt=re.sub(r'\s','',re.sub(r'<[^>]+>','',T));ot=re.sub(r'\s','',''.join(x['n'][4:] if '-' in x['n'] else x['n'] for x in[]))
    kept=sum(len(re.sub(r'\s','',b['l']+b['x'].replace(' [수식·그림은 법제처 원문에서 확인]',''))) for a in A for b in a['b'])+sum(len(re.sub(r'\s','',(a['n'].split('-')[-1])+a['t'])) for a in A)
    print('실무기준',len(A),'제목',len(B),'항목, 글자',len(nt),kept,'이어진 줄',lost)
    return g('행정규칙명'),g('시행일자'),g('발령번호'),g('소관부처명')+g('행정규칙종류'),B
for f in _z[1].namelist():
    if f.startswith('행정규칙_'):x=rule(f);P[nz(x[0])]=x
shutil.rmtree('d',ignore_errors=True);os.mkdir('d')
old={a['i']:a for a in json.load(open('law.json'))}
idx=[];st=collections.Counter()
mains=[k for k in P if not re.search('시행령$|시행규칙$',k)];UP=lambda k:re.sub('시행령$|시행규칙$','',k);decs=[k for k in P if k not in mains and UP(k) in P];REV={}
for q,k in enumerate(sorted(mains)+sorted(decs)):
    nm,ef,no,kind,A=P[k];full=0
    for a in A:
        if k=='행정소송법':
            o=old.get(a['i']);ob=[b for b in o['b'] if not b.get('f')] if o else []
            if a['t']=='(삭제)':a['b']=[];continue
            full=1
            if o and [nz(b['x']) for b in ob]==[nz(b['x']) for b in a['b']] and all(len(x['x'])==len(y['x']) for x,y in zip(ob,a['b'])):
                for x,y in zip(ob,a['b']):y['k']=x['k']
                for f in 'ygme':a[f]=o[f]
                continue
            print('행정소송법 개정 조문, 자동 빈칸:',a['i'])
            for f in 'ygme':
                if o and f in o:a[f]=o[f]
            left=12
            for b in a['b']:
                b['k']=[] if b.get('p') or left<1 else auto(b['x'],min(4,left));left-=len(b['k'])
        else:
            left=12
            for b in a['b']:
                b['k']=[] if b.get('p') or a['t']=='(삭제)' or left<1 else auto(b['x'],min(4,left));left-=len(b['k'])
            for b in a['b']:
                h=b['x'].find('[수식·그림은');b['k']=[y for y in b['k'] if h<0 or y[1]<=h]
            if a['t']=='(삭제)':a['b']=[]
            elif left==12:
                for b in a['b']:
                    if not b.get('p') and not b['k']:
                        b['k']=fallback(b['x'])
                        if b['k']:break
            if a['t']!='(삭제)':st['무빈칸']+=not any(b['k'] for b in a['b']);st['조']+=1;st['빈칸']+=12-left
    # 시행령·규칙 연결
    w=k+'_위임.xml';R={};arts=[]
    if w in N:
        pos={}
        for e in ET.fromstring(z.read(w)).iter('위임조문정보'):
            i=aid(e.findtext('조정보/조문번호'),e.findtext('조정보/조문가지번호'))
            cur=None
            for inf in e.findall('위임정보'):
                for c in inf:
                    if c.tag=='위임법령제목':cur=nz(c.text or '')
                    if c.tag=='위임법령조문정보' and cur in(k+'시행령',k+'시행규칙') and cur in P:
                        j=aid(c.findtext('위임법령조문번호') or 0,c.findtext('위임법령조문가지번호'))
                        if (cur,j) not in pos:
                            hit=[a for a in P[cur][4] if a['i']==j and a['t']!='(삭제)']
                            if not hit:continue
                            a=hit[0];pos[cur,j]=len(arts);arts.append({'k':cur[len(k):],'i':j,'t':a['t'],'b':[{x:y for x,y in b.items() if x!='k'} for b in a['b']]})
                        R.setdefault(str(i),[]);
                        if pos[cur,j] not in R[str(i)]:R[str(i)].append(pos[cur,j])
                        REV.setdefault((cur,j),set()).add(i)
    if k=='행정소송법':
        for a in P['행정소송규칙'][4]:
            for i,n in {9:5,14:6,20:16,23:10,28:14}.items():
                if a['i']==n:R[str(i)]=[len(arts)];arts.append({'k':'행정소송규칙','i':n,'t':a['t'],'b':[{x:y for x,y in b.items() if x!='k'} for b in a['b']]})
    if k in decs:
        up=UP(k);pp={}
        for (dk,j),S2 in REV.items():
            if dk!=k:continue
            for i in sorted(S2):
                if i not in pp:
                    hit=[x for x in P[up][4] if x['i']==i]
                    if not hit:continue
                    h=hit[0];pp[i]=len(arts);arts.append({'k':'위임한 법률','i':i,'t':h['t'],'b':[{x:y for x,y in b.items() if x!='k'} for b in h['b']]})
                R.setdefault(str(j),[]).append(pp[i])
    live=[a for a in A if a['t']!='(삭제)']
    json.dump({'n':nm,'ef':ef,'no':no,'kind':kind,'a':A},open(f'd/l{q}.json','w'),ensure_ascii=False,separators=(',',':'))
    json.dump({'r':R,'a':arts},open(f'd/r{q}.json','w'),ensure_ascii=False,separators=(',',':'))
    st['연결']+=len(R);idx.append({'q':q,'n':nm,'c':len(live),'f':full,**({'up':P[UP(k)][0],'ty':'령' if k.endswith('시행령') else '칙'} if k in decs else {})})
json.dump(idx,open('idx.json','w'),ensure_ascii=False,separators=(',',':'))
sz=[os.path.getsize('d/'+f) for f in os.listdir('d')];print(len(idx),'법',sum(x['c'] for x in idx),'조문',dict(st),sum(sz)//1024,'KB 최대',max(sz)//1024)
for k in('민법','상법'):
    A=P[k][4];print(k,[(p,len({(a['c'],a['s']) for a in A if a['p']==p})) for p in dict.fromkeys(a['p'] for a in A)])
for k,i in(('민법',750),('근로기준법',23),('특허법',29),('소득세법',20002)):
    a=[a for a in P[k][4] if a['i']==i][0];print(k,i,a['c'],a['s'],a['t'],[(b['l'],b['x'][:70],[b['x'][s:e] for s,e in b['k']]) for b in a['b'][:4]])
print('제목없음',sum(a['t']=='제목 없음' for k in mains for a in P[k][4]),'잔여태그',[ (k,a['i'],b['x'][:80]) for k in mains for a in P[k][4] for b in a['b'] if re.search('<(개정|신설|img)',b['x'])][:5])
