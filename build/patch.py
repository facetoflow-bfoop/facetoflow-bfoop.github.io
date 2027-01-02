import re,json
s=open('page_single.html').read()
def r(a,b,n=1):
    global s
    c=s.count(a);assert c==n or n<0 and c>0,(c,a[:90]);s=s.replace(a,b)
# 이름
r('제${a.i}조','${lab(a)}',-1);r('<b>${a.i}조</b>','<b>${lab(a,1)}</b>',-1)
r('`${l[0].i}조~${l.at(-1).i}조`:`${l[0].i}조`','`${lab(l[0],1)}~${lab(l.at(-1),1)}`:lab(l[0],1)',2)
r("z?a.i:`","z?lab(a,2):`",2);r("${lb}>${a.i}</button>","${lb}>${lab(a,2)}</button>")
# 화면 글
r('<h1>행정소송법</h1><p id="msum">','<h1 class="ln"></h1><p id="msum">')
r('<button class="lk" data-go="intro">','<button class="lk" id="ilk" data-go="intro">')
r('<p>행정소송법 4단계. 조문을 펼쳐','<p><span class="ln"></span>. 조문을 펼쳐')
r('조문: 법률 제21615호(2026. 5. 12. 시행), 행정소송규칙(2024. 3. 1. 시행). 공개 저장소 legalize-kr의 국가법령정보센터 자료. 요약과 빈칸은 검수 전이에요.</p>','<span id="src"></span></p>')
r('<h1>감정평가사 2차</h1><p>공부할 법을 고르세요.</p>','<h1 id="ext"></h1><p>공부할 법을 고르세요.</p>')
r('<p>데모에서는 감정평가사만 열려 있어요.</p>','<p>현행 법 79개로 조문을 외울 수 있어요.</p>')
r('<ul class="pick w" id="laws"></ul>','<div class="w"><p class="note" id="lst" role="status" style="padding-top:14px">시험별 법 목록은 확인 중인 초안이에요. 조문 출처: 법제처 국가법령정보센터.</p></div><ul class="pick w" id="laws"></ul>')
r('<div class="hs" id="hs"','<div class="chips" id="pt1"></div><div class="hs" id="hs"')
r('.none{padding','.pre{white-space:pre;overflow-x:auto;font:13px/1.5 "D2Coding",monospace}.pick button b{font-weight:inherit}.pick button b small{display:block;font-size:14px;font-weight:400;color:var(--sub);line-height:1.3}.none{padding')
# 데이터
a=s.index("const D=__DATA__;");s=s[:a]+"const IDX=__IDX__,AL=__ALIAS__,EX=__EXAMS__;let D=[],live=[],LN='',LF='',HE=0,META={},PTS=[],PT='';\n"+s[a+len("const D=__DATA__;"):].lstrip('\n')
r("const KEY='jomun-demo-1',base=","const PF=['mode','kw','mm','view','full'],kof=n=>n=='행정소송법'?'jomun-demo-1':'jomun-demo-1:'+n,get=k=>{try{return JSON.parse(localStorage.getItem(k)||'{}')}catch(e){return{}}},base=")
r("let S={...base};try{S={...base,...JSON.parse(localStorage.getItem(KEY)||'{}')}}catch(e){}","let G=get('jomun-ui'),S=structuredClone(base);")
r("const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};","""const save=()=>{for(const p of PF)G[p]=S[p];try{if(LF)localStorage.setItem(kof(LF),JSON.stringify(S));localStorage.setItem('jomun-ui',JSON.stringify(G))}catch(e){}};
const lab=(a,k)=>{if(a.n)return k==2?a.n.split('-')[1]||a.n:a.n;const n=a.i%10000,g=Math.floor(a.i/10000);return k==2?n+(g?'의'+g:''):(k?'':'제')+n+'조'+(g?'의'+g:'')},nm=t=>{const m=t.match(/^(제\\d+([편장절관])(?:의\\d+)?)\\s*(.*)$/);if(m)return[m[1],m[3]||m[1],m[1].slice(1)];const w=t.split(' > ').at(-1).match(/^(\\d[\\d.]*) (.+)$/);return w?[w[1],w[2],w[1]]:[t,t,'조문']},DP=()=>PTS.length?D.filter(a=>a.p==PT):D,ST=()=>HE?[0,1,2,3,4]:[1,2,3,4],DN=k=>ST().indexOf(k)+1,al=n=>AL[n]||n;
async function load(n){const x=IDX.find(x=>x.n==n);if(!x)throw 0;const get2=async t=>{const r=await fetch(`d/${t}c${x[t]}.json`);if(!r.ok)throw 0;return(await r.json())[x.q]},j=await get2('l');
D=j.a;META=j;LF=n;LN=al(n);HE=x.f;live=D.filter(a=>a.t!='(삭제)');PTS=[...new Set(D.map(a=>a.p).filter(Boolean))];if(PTS.length&&D.some(a=>!a.p))D.forEach(a=>a.p=a.p||PTS[0]);PT=PTS[0]||'';MP0=new Map(D.map(a=>[a.i,a]));
S={...structuredClone(base),...get(kof(n))};for(const p of PF)if(p in G)S[p]=G[p];if(!HE&&S.mode=='s')S.mode='b';G.law=n;F='all';Q=$('q').value='';open=new Set;shown=new Set;edit=0;SF='';MF='';HD=false;J=MY=0;CUR={2:0,4:0};SC={2:'all',4:'all'};REV=0;OP=new Set;SEL2=0;peek=new Set;shut=new Set;IX='';
document.querySelectorAll('.ln').forEach(e=>e.textContent=LN);$('ilk').hidden=!HE;const ef=j.ef;$('src').textContent=`출처: 법제처 국가법령정보센터, ${j.n} (${j.kind} 제${/^\\d+$/.test(j.no)?+j.no:j.no}호, ${+ef.slice(0,4)}. ${+ef.slice(4,6)}. ${+ef.slice(6)}. 시행). ${HE?'요약, 쉬운 설명, 빈칸은 이 앱이 만든 학습 자료이고 검수 전이에요.':'빈칸은 이 앱이 자동으로 만든 것이에요. 어색하면 빈칸 편집으로 고치세요.'}`;
all();get2('r').then(o=>{if(LF!=n)return;for(const i in o.r){const a=A(i);if(a)a.z=o.r[i].map(q=>o.a[q])}for(const i of open)one(i)}).catch(()=>{})}
let MP0=new Map;""")
r("const live=D.filter(a=>a.t!='(삭제)'),A=i=>D.find(a=>a.i==i),rk","const A=i=>MP0.get(+i),rk")
a=s.index("$('exams').innerHTML=");b=s.index("const sec=a=>");s=s[:a]+"""$('exams').innerHTML=Object.keys(EX).map(x=>`<li><button class="go" data-ex="${x}">${x}<span>${EX[x].flatMap(g=>g[1]).length}개 법</span></button></li>`).join('')+`<li><button class="go" data-ex="">모든 법 보기<span>${IDX.length}개 법</span></button></li>`;
function lawsV(){const g=EX[G.ex]||[['가나다순',IDX.map(x=>x.n)]];$('ext').textContent=EX[G.ex]?G.ex:'모든 법';$('laws').innerHTML=g.map(([t,l])=>`<li><h2>${t}</h2></li>`+l.map(n=>{const x=IDX.find(x=>x.n==n);return `<li><button class="go" data-law="${E(n)}"><b>${E(al(n))}${al(n)!=n?`<small>${E(n)}</small>`:''}</b><span>${x.f?'해설 있음, ':''}${x.c}개 조문</span></button></li>`}).join('')).join('')}
"""+s[b:]
r("const sec=a=>a.c+(a.s?' · '+a.s:'')","const sec=a=>(a.p&&a.p!=a.c?a.p+' · ':'')+a.c+(a.s?' · '+a.s:'')")
# 단계
r("=>!k?secs().filter(c=>S.rd[c]).length:k==1?(S.s1?1:0)","=>!k?secs().filter(c=>S.rd[c]).length:k==1?(S.s1?1:0)")
r("now=()=>[0,1,2,3,4].find","now=()=>ST().find")
r("$('path').innerHTML=[0,1,2,3,4].map","$('path').style.gridTemplateColumns=`repeat(${ST().length},1fr)`;$('path').innerHTML=ST().map")
r("<span>${k+1}. ${['이해'","<span>${DN(k)}. ${['이해'")
r("n<2?`${n+1}단계","n<2?`${DN(n)}단계");r(": ${n+1}단계 ${SN[n]}",": ${DN(n)}단계 ${SN[n]}")
r("빈칸 끝. 5단계 백지복습으로","빈칸 끝. 백지복습으로")
r("'1단계. 외우지","'외우지");r("'2단계. 뼈대","'뼈대");r("'3단계. 조 번호","'조 번호");r("'5단계. 조문 이름","'조문 이름")
r("다 이해했어요. 2단계 구조 익히기로","다 이해했어요. 구조 익히기로");r("`${un} ${k+1}단계를 끝냈어요`","`${un} ${SN[k]} 끝`");r("4단계 빈칸 넣기","빈칸 넣기로")
r("""<button data-course="rank"><b>중요도 순서로 암기</b><small>시험이 가까울 때.""","""<button data-course="rank" ${live.some(a=>rk(a))?'':'disabled'}><b>중요도 순서로 암기</b><small>${!live.some(a=>rk(a))?'이 법은 아직 중요도가 없어요. 조문을 열어 1~3순위를 직접 표시하면 쓸 수 있어요.':'시험이 가까울 때. '+""")
r("""${[1,2,3,0].map(r=>RN[r]+' '+live.filter(a=>rk(a)==r).length+'개').join(', ')} 차례로 외워요.""","""[1,2,3,0].map(r=>RN[r]+' '+live.filter(a=>rk(a)==r).length+'개').join(', ')+' 차례로 외워요.'}""")
r("제1장부터 절 하나씩","처음부터 한 묶음씩")
r("</b></i></small></button>`).join('');delete c","</b></i></small></button>`).join('');delete c")
# 구조도
r(",nm=t=>t.match(/^(제(\\d+)([장절])) (.*)/),\nbl=",",\nbl=")
r("function smap(){const z=mini(),cs=[...new Set(D.map(a=>a.c))]","function smap(){const X=DP(),z=mini(),cs=[...new Set(X.map(a=>a.c))],nc=new Set(X.map(sec)).size,pi=PTS.indexOf(PT)")
r("say[id]=m[1]+' '+m[4]","say[id]=m[0]+(m[1]!=m[0]?' '+m[1]:'')");r('aria-label="${m[1]} ${o?E(m[4])','aria-label="${m[0]} ${o?E(m[1])');r("${z?m[2]+m[3]:`<span>${m[1]}<br><span class=\"hn\">${E(m[4])}</span></span>`}","${z?m[2]:`<span>${m[0]}<br><span class=\"hn\">${E(m[1])}</span></span>`}")
r("const tree=cs.map((c,i)=>{const l=D.filter","const tree=cs.map((c,i)=>{const l=X.filter")
r("${node('c'+i,c,","${node('c'+pi+'_'+i,c,");r("${node('s'+j,x,'sb')}${leafs('l'+j,m,nm(x)[1])}","${node('s'+pi+'_'+j,x||'조문','sb')}${leafs('l'+pi+'_'+j,m,nm(x||'조문')[0])}");r("leafs('l'+si++,l,nm(c)[1])","leafs('l'+pi+'_'+si++,l,nm(c)[0])")
r("행정소송법은 모두 ${bl('t1',cs.length+'개 장')} ${bl('t2',live.length+'개 조문')}이에요.","${E(LN)}: ${PTS.length?bl('t1',PTS.length+'개 편'):bl('t1',cs.length+'개 장')} ${bl('t2',live.length+'개 조문')}")
r("""<div class="hs" id="ss" tabindex="0" aria-label="가로 구조도"><div class="hz sq ${z?'sm':'big'}${!z&&!wideW()?' full':''}"><div class="root">행정소송법</div>""","""${parts()}<div class="hs" id="ss" tabindex="0" aria-label="가로 구조도"><div class="hz sq ${z?'sm':'big'}" style="${hw(nc,z)}"><div class="root">${E(PT||LN)}</div>""")
r("43조는 삭제된 조문이라 개수에서 뺐어요.","삭제된 조문은 개수에서 뺐어요.")
r("const mini=()=>","const parts=()=>PTS.length?`<div class=\"chips\" style=\"margin-top:14px\">${PTS.map((p,i)=>`<button data-pt=\"${i}\" aria-pressed=\"${p==PT}\">${E(p)}</button>`).join('')}</div>`:'',hw=(n,z)=>`min-width:${z?Math.max(n*34,0):n*(wideW()?112:150)}px`;\nconst mini=()=>")
r("function horiz(){const z=small(),ch=[...new Set(D.map(a=>a.c))],cut=(t,u)=>z?t.match(/^제(\\d+)/)[1]+u:E(t).replace(' ','<br>');","function horiz(){const X=DP(),z=small(),ch=[...new Set(X.map(a=>a.c))],nc=new Set(X.map(sec)).size,cut=t=>z?nm(t||'조문')[2]:E(t||'조문').replace(' ','<br>');$('pt1').innerHTML='';")
r("""<div class="hz ${z?'sm':'big'}${!z&&!wideW()?' full':''}"><div class="root">행정소송법</div>""","""<div class="hz ${z?'sm':'big'}" style="${hw(nc,z)}"><div class="root">${E(PT||LN)}</div>""")
i=s.index("$('hs').innerHTML=");j=s.index("function info()");h=s[i:j].replace("D.filter(a=>a.c==c)","X.filter(a=>a.c==c)");s=s[:i]+h+s[j:]
r("if(hv)horiz();info();const ch=[...new Set(D.map(a=>a.c))],","if(hv)horiz();$('pt1').outerHTML=`<div id=\"pt1\">${parts()}</div>`;info();const X=DP(),ch=[...new Set(X.map(a=>a.c))],")
r("$('msum').textContent=`${ch.length}장 ${new Set(D.filter(a=>a.s).map(sec)).size}절, 외울 조문 ${live.length}개`","const nc=new Set(D.map(a=>a.p+a.c)).size,ns=new Set(D.filter(a=>a.s).map(sec)).size;$('msum').textContent=`${PTS.length?PTS.length+'편 ':''}${nc}장${ns?' '+ns+'절':''}, 외울 조문 ${live.length}개`")
i=s.index("$('tree').innerHTML=ch.map");j=s.index("function route(){");h=s[i:j].replace("D.filter(a=>a.c==c)","X.filter(a=>a.c==c)");s=s[:i]+(h if not hasattr(h,'x') else h)+s[j:]
r("if(v=='map')map();","if(v=='laws')lawsV();if(!D.length&&!['home','laws'].includes(v)){location.hash='laws';return}if(!HE&&(v=='intro'||!st)){location.hash='map';return}if(v=='map')map();")
r("[['b','빈칸'],['s','요약'],['o','원문']].map","[['b','빈칸'],...(HE?[['s','요약']]:[]),['o','원문']].map");r("$('seg').innerHTML=","$('seg').style.gridTemplateColumns=`repeat(${HE?3:2},1fr)`;$('seg').innerHTML=")
r('<p>2026년 5월 12일에 삭제된 조문이에요.</p>','<p>삭제되었거나 다른 조로 옮겨져 내용이 없는 조문이에요.</p>',2)
r("<p class=\"ez\">${E(a.y)}</p>","${a.y?`<p class=\"ez\">${E(a.y)}</p>`:''}")
r("${b.f?'<em>2028. 3. 1. 시행 예정</em>':''}${b.f?E(b.x):txt(a,j)}","${txt(a,j)}")
r("if(a.z)h+=`<details class=\"rel\"><summary>관련 규칙: 행정소송규칙 ${a.z.n} (${a.z.t})</summary><div>${a.z.b.map(","if(a.z)for(const y of a.z)h+=`<details class=\"rel\"><summary>${y.k} ${lab(y)} (${E(y.t)})</summary><div>${y.b.map(")
r("return h+E(x.slice(p))}\nfunction body","h+=E(x.slice(p));return b.p?`<div class=\"pre\">${h}</div>`:h}\nfunction body")
i=s.index("if(a.z)for");j=s.index("return `<div class=\"bd\">${h}<div class=\"set\">");s=s[:i]+s[i:j].replace("<div>${E(b.x)}</div>","<div ${b.p?'class=\"pre\"':''}>${E(b.x)}</div>")+s[j:]
r("/^\\d+$/.test(n)?a.i==n:","/^\\d+(의\\d+)?$/.test(n)?lab(a,2)==n:")
r("const t=a.c+(a.s?' · '+a.s:'');if(t!=c)","const t=sec(a);if(t!=c)")
r("return '행정소송법 검수 결과\\n'","return LN+' 검수 결과\\n'")
r("if(d.open){location.hash=S.s0?'map':'intro';return}","""if('ex'in d){G.ex=d.ex;save();location.hash='laws';return}
if(d.law){const m=$('lst'),o=m.textContent;m.textContent=al(d.law)+' 여는 중이에요.';load(d.law).then(()=>{m.textContent=o;save();location.hash=HE&&!S.s0?'intro':'map'}).catch(()=>{m.textContent='법을 열지 못했어요. 인터넷 연결을 확인하고 다시 눌러 주세요.'});return}
if(d.pt){PT=PTS[d.pt];IX='';$('v-drill').hidden?map():drill();return}""")
r("const SEL='[data-rs]","const SEL='[data-ex],[data-law],[data-pt],[data-rs]");r("[data-rd],[data-open],","[data-rd],")
r("[...l].sort((a,b)=>(rk(a)||9)-(rk(b)||9)||a.i-b.i)","[...l].sort((a,b)=>(rk(a)||9)-(rk(b)||9))")
r("hot?.snapshot?.(()=>({S,","hot?.snapshot?.(()=>({LF,PT,S,")
r("/^([csl]\\d+|t[12])$/","/^([csl]-?\\d+_\\d+|t[12])$/")
r("const boot=d=>{if(d?.S){","const boot=async d=>{const h=location.hash.slice(1),w=d?.LF||G.law;if(w&&h&&h!='laws')try{await load(w)}catch(e){}if(d?.S&&d.LF&&d.LF==LF){PT=d.PT||PT;")
r("shut=new Set(d.shut);$('q').value=Q}all();route();","shut=new Set(d.shut);$('q').value=Q}if(D.length)all();route();")
A={'감정평가 및 감정평가사에 관한 법률':'감정평가법','공익사업을 위한 토지 등의 취득 및 보상에 관한 법률':'토지보상법','부동산 가격공시에 관한 법률':'부동산공시법','국토의 계획 및 이용에 관한 법률':'국토계획법','공간정보의 구축 및 관리 등에 관한 법률':'공간정보관리법','도시 및 주거환경정비법':'도시정비법','동산ㆍ채권 등의 담보에 관한 법률':'동산채권담보법','노동조합 및 노동관계조정법':'노동조합법','근로자퇴직급여 보장법':'퇴직급여법','기간제 및 단시간근로자 보호 등에 관한 법률':'기간제법','파견근로자 보호 등에 관한 법률':'파견법','남녀고용평등과 일ㆍ가정 양립 지원에 관한 법률':'남녀고용평등법','근로자참여 및 협력증진에 관한 법률':'근로자참여법','고용보험 및 산업재해보상보험의 보험료징수 등에 관한 법률':'보험료징수법','산업재해보상보험법':'산재보험법','상속세 및 증여세법':'상증세법','국제조세조정에 관한 법률':'국제조세조정법','주식회사 등의 외부감사에 관한 법률':'외부감사법','자유무역협정의 이행을 위한 관세법의 특례에 관한 법률':'FTA관세특례법','가족관계의 등록 등에 관한 법률':'가족관계등록법','가족관계의 등록 등에 관한 규칙':'가족관계등록규칙','대한민국헌법':'헌법','외국인근로자의 고용 등에 관한 법률':'외국인고용법','공무원의 노동조합 설립 및 운영 등에 관한 법률':'공무원노조법','교원의 노동조합 설립 및 운영 등에 관한 법률':'교원노조법','수출용 원재료에 대한 관세 등 환급에 관한 특례법':'환급특례법','국가회계기준에 관한 규칙':'국가회계기준규칙','지방자치단체 회계기준에 관한 규칙':'지방회계기준규칙','상가건물 임대차보호법':'상가임대차법','주택임대차보호법':'주택임대차법','집합건물의 소유 및 관리에 관한 법률':'집합건물법','가등기담보 등에 관한 법률':'가등기담보법','부동산 실권리자명의 등기에 관한 법률':'부동산실명법'}
idx=json.load(open('idx.json'));nz=lambda x:re.sub(r'[\sㆍ·]','',x);
for _x in idx:
    if _x.get('up'):A[_x['n']]=A.get(_x['up'],_x['up'])+(' 시행령' if _x['ty']=='령' else ' 시행규칙')
nm={nz(x['n']):x['n'] for x in idx};inv={nz(v):k for k,v in A.items()}
def L(t):
    o=[]
    for x in t.split():
        k=nz(inv.get(nz(x),x))
        if k in nm:o.append(nm[k])
        else:print('아직 없는 법',x)
    return o
EX={'감정평가사':[['2차 법규','행정소송법 행정심판법 행정기본법 행정절차법 행정대집행법 국가배상법 토지보상법 감정평가법 감정평가에관한규칙 부동산공시법'],['2차 실무, 이론','감정평가실무기준'],['1차','민법 국토계획법 건축법 공간정보관리법 국유재산법 도시정비법 부동산등기법 감정평가법 부동산공시법 동산채권담보법']],
'공인노무사':[['노동법 1','근로기준법 파견법 기간제법 산업안전보건법 직업안정법 남녀고용평등법 최저임금법 퇴직급여법 임금채권보장법 근로복지기본법 외국인고용법'],['노동법 2','노동조합법 근로자참여법 노동위원회법 공무원노조법 교원노조법'],['사회보험','사회보장기본법 고용보험법 산재보험법 국민연금법 국민건강보험법 보험료징수법'],['행정쟁송, 민사','행정소송법 행정소송규칙 행정심판법 민법 민사소송법']],
'세무사':[['세법','국세기본법 국세징수법 조세범처벌법 법인세법 소득세법 부가가치세법 상증세법 개별소비세법 조세특례제한법 국제조세조정법'],['지방세','지방세기본법 지방세징수법 지방세법 지방세특례제한법'],['1차 선택','행정소송법 민법 상법 민사소송법'],['참고','종합부동산세법']],
'공인회계사':[['세법','국세기본법 법인세법 소득세법 부가가치세법 상증세법 조세특례제한법 지방세법'],['정부회계','국가회계기준규칙 지방회계기준규칙'],['상법, 감사','상법 외부감사법 공인회계사법']],
'변리사':[['산업재산권','특허법 실용신안법 상표법 디자인보호법'],['민사, 기타','민법 민사소송법 저작권법']],
'법무사':[['헌법, 민사','헌법 민법 상법 가족관계등록법 가족관계등록규칙 민사소송법 민사소송규칙 민사집행법 민사집행규칙'],['등기, 공탁','부동산등기법 부동산등기규칙 상업등기법 상업등기규칙 비송사건절차법 공탁법 공탁규칙'],['형사','형법 형사소송법 형사소송규칙']],
'관세사':[['관세, 무역','관세법 FTA관세특례법 환급특례법 대외무역법 외국환거래법'],['내국소비세','부가가치세법 개별소비세법 주세법']],
'변호사':[['공법','헌법 헌법재판소법 행정소송법 행정심판법 행정기본법 행정절차법 국가배상법'],['민사','민법 상법 민사소송법 민사집행법 주택임대차법 상가임대차법 집합건물법 가등기담보법 부동산실명법 어음법 수표법'],['형사','형법 형사소송법']]}
EX={k:[[g,L(t)] for g,t in v] for k,v in EX.items()}
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
used={n for v in EX.values() for g in v for n in g[1]};print('시험에 안 묶인 법',[x['n'] for x in idx if x['n'] not in used])
r("(a.t+a.b.map(b=>b.x).join(''))","((a.n||'')+a.t+a.b.map(b=>b.x).join(''))")
r('class="h" data-o=','''class="h${a.n?' wn':''}" data-o=''')
r('Math.max(n*34,0)','n*(D[0]?.n?74:34)')
j=s.rindex('</style>');s=s[:j]+'.h.wn{grid-template-columns:auto 1fr auto!important}\n'+s[j:]

# 시험지 디자인, 다크모드
s=s.replace('노란 칸','파란 칸')
r('<p>현행 법 79개로 조문을 외울 수 있어요.</p>','<p>현행 법령과 기준 97개로 조문을 외울 수 있어요.</p>')
r('family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap','family=Gothic+A1:wght@500;700;900&family=Nanum+Pen+Script&display=swap')
r('<h1 id="ext"></h1><p>공부할 법을 고르세요.</p>','<div class="sh"><h1 id="ext"></h1><div><p>외운 조문<b id="sm1"></b></p><p>남은 조문<b id="sm2"></b></p></div></div><p style="margin-top:14px">외울 법을 고르세요.</p>')
r("const x=IDX.find(x=>x.n==n);return `<li><button class=\"go\" data-law","const x=IDX.find(x=>x.n==n),dn=Math.min(x.c,Object.values(get(kof(n)).done||{}).filter(v=>v=='o').length);seen[n]=[x.c,dn];return `<li><button class=\"go${dn==x.c?' all':''}\" data-law")
r("<span>${x.f?'해설 있음, ':''}${x.c}개 조문</span></button></li>`}).join('')).join('')}","${dn?`<span class=\"pg\">${dn==x.c?'다 외움!':dn+' / '+x.c}</span>`:`<span>${x.f?'해설 있음, ':''}${x.c}개 조문</span>`}</button></li>`}).join('')).join('');const v=Object.values(seen),t=v.reduce((a,b)=>a+b[0],0),d=v.reduce((a,b)=>a+b[1],0);$('sm1').textContent=d.toLocaleString()+'개';$('sm2').textContent=(t-d).toLocaleString()+'개'}")
r("function lawsV(){const g=","function lawsV(){const seen={},g=")
j=s.rindex('}',0,s.rindex('</script>'));s=s[:j]+"""
const dark=()=>{const t=document.documentElement;return(t.dataset.th||t.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'))=='dark'},
thm=()=>{if(G.th)document.documentElement.dataset.th=G.th;const d=dark();document.querySelectorAll('.thm').forEach(b=>{b.innerHTML=(d?'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M5 5l1.7 1.7M17.3 17.3 19 19M19 5l-1.7 1.7M6.7 17.3 5 19"/></svg>밝게':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5Z"/></svg>어둡게');b.setAttribute('aria-label',d?'밝은 화면으로 바꾸기':'어두운 화면으로 바꾸기')})};
document.querySelectorAll('.top>.w').forEach(w=>{const b=document.createElement('button');b.className='thm';b.onclick=e=>{e.stopPropagation();G.th=dark()?'light':'dark';save();thm()};w.prepend(b)});thm();
matchMedia('(prefers-color-scheme:dark)').addEventListener('change',thm);new MutationObserver(thm).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
"""+s[j:]
j=s.rindex('</style>');s=s[:j]+open('skin.css',encoding='utf-8').read()+s[j:]
import nav;s=nav.run(s)
import tnav;s=tnav.run(s)
import simple;s=simple.run(s)
import pick;s=pick.run(s)
import rank;s=rank.run(s)
import lawsdec;s=lawsdec.run(s)
import expand;s=expand.run(s)
import zoom;s=zoom.run(s)
import tabs3;s=tabs3.run(s)
import pop;s=pop.run(s)
import scope;s=scope.run(s,idx)
import nos;s=nos.run(s)
import pen;s=pen.run(s)
import prk;s=prk.run(s)
import ring;s=ring.run(s)
import rf;s=rf.run(s)
import col;s=col.run(s)
import circ;s=circ.run(s)
import noic;s=noic.run(s)
import bak;s=bak.run(s)
import fit;s=fit.run(s)
import kwl;s=kwl.run(s)
import dmz;s=dmz.run(s)
import kwm;s=kwm.run(s)
import dzh;s=dzh.run(s)
import prl;s=prl.run(s)
import mzb;s=mzb.run(s)
import tut;s=tut.run(s)
import bkf;s=bkf.run(s)
import lbl;s=lbl.run(s)
import fold;s=fold.run(s)
import bkall;s=bkall.run(s)
import rst;s=rst.run(s)
import gd;s=gd.run(s)
import myx;s=myx.run(s)
import rev;s=rev.run(s)
import aisum;s=aisum.run(s)
import skn;s=skn.run(s)
import lay;s=lay.run(s)
import copytxt as _cp;s=_cp.run(s)
import relpen;s=relpen.run(s)
import dzc0;s=dzc0.run(s)
import okm;s=okm.run(s)
import mhd;s=mhd.run(s)
import agr;s=agr.run(s)
s=s.replace('__IDX__',J(idx)).replace('__ALIAS__',J(A)).replace('__EXAMS__',J(EX))
open('index.html','w').write(s);open('page.html','w').write(s);print(len(s))
