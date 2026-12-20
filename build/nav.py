# 메뉴 정리: 법 목록 -> 법 (외우기 / 구조도 / 조문) -> 단계
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def run(t):
    global s
    s=t
    # 첫 화면, 법 목록
    r('<button class="back" data-go="">‹ 시험 선택</button>','<button class="back" data-go="">시험 바꾸기</button>')
    r('<p style="margin-top:14px">외울 법을 고르세요.</p></div></header><div class="w"><p class="note" id="lst" role="status" style="padding-top:14px">시험별 법 목록은 확인 중인 초안이에요. 조문 출처: 법제처 국가법령정보센터.</p></div><ul class="pick w" id="laws"></ul>','<div id="agn"></div><p class="note" id="lst" role="status" style="padding-top:14px"></p></div></header><ul class="pick w" id="laws"></ul><div class="w"><p class="note" style="padding:20px 0 40px">시험별 법 목록은 확인 중인 초안이에요. 조문 출처: 법제처 국가법령정보센터.</p></div>')
    r("function lawsV(){","function lawsV(){$('agn').innerHTML=IDX.some(x=>x.n==G.law)?`<button class=\"big1\" data-law=\"${E(G.law)}\"><small>이어서 외우기</small><b>${E(al(G.law))}</b></button>`:'';")
    # 외우기 화면, 묶음 고르기 화면
    r('<section id="v-map" hidden>','''<section id="v-study" hidden><header class="top"><div class="w"><button class="back" data-go="laws">‹ 법 목록</button><h1 class="ln"></h1><div class="bars" id="stb"></div></div></header><div class="w" id="st"></div></section>
<section id="v-range" hidden><header class="top"><div class="w"><button class="back" data-go="study">‹ 외우기</button><h1>어디를 외울까요?</h1><p>고른 묶음으로 이름, 빈칸, 백지복습을 해요.</p></div></header><div class="w" id="rgv"></div></section>
<nav id="tabs" aria-label="법 메뉴" hidden><div><button data-tab="study"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="m4 20 1-4.5L16.500 4 20 7.500 8.500 19 4 20ZM14 6.500l3.500 3.500"/></svg>외우기</button><button data-tab="map"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M9 3h6v5H9zM3 16h5v5H3zM16 16h5v5h-5zM12 8v4M5.500 16v-4h13v4"/></svg>구조도</button><button data-tab="list"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h10"/></svg>조문</button></div></nav>
<section id="v-map" hidden>''')
    r('<button class="back" data-go="laws">‹ 법 선택</button><h1 class="ln"></h1><p id="msum"></p><button class="lk" id="ilk" data-go="intro">이 법이 뭔지 쉽게 보기</button><div id="course"></div><div class="path" id="path"></div>','<button class="back" data-go="laws">‹ 법 목록</button><h1><span class="ln"></span> 구조도</h1><p id="msum"></p>')
    r('<button class="go" id="cont"></button><button id="hd">','<button id="hd">')
    r('<button class="back" data-go="map">‹ 전체 구조</button><h1 id="dt">','<button class="back" data-go="study">‹ 외우기</button><h1 id="dt">')
    r('<button class="back" data-go="laws">‹ 법 선택</button><h1>행정소송법이','<button class="back" data-go="study">‹ 외우기</button><h1>행정소송법이')
    r('<button class="back" data-go="map">‹ 전체 구조</button><h1>빈칸 넣기</h1><p><span class="ln"></span>. 조문을 펼쳐 빈칸을 떠올리고 눌러서 확인하세요.</p>','<button class="back" id="lbk"></button><h1 id="lh1"></h1><p id="lp"></p>')
    r('<h2>검수가 끝났다면</h2>','<h2>바꾼 내용 복사</h2>')
    r("$('ilk').hidden=!HE;","")
    r("G.law=n;F='all'","G.law=n;if(!S.course)S.course='sec';F='all'")
    i=s.index('function courses(){');j=s.index('function nxs(){')
    s=s[:i]+'''const SD={0:'쉬운 설명을 한 번 읽어요',1:'장과 절의 뼈대를 떠올려요',2:'번호를 보고 제목을 떠올려요',3:'조문 속 중요한 말을 채워요',4:'아무것도 안 보고 적어 봐요'};let IN3=false;
const goTxt=()=>{const n=now();if(n!=null)return[`data-step="${n}"`,n<2?'법 전체':unit().n,`${DN(n)}단계 ${SN[n]}`];const q=nextU();return q<0?['data-step="4"','법 전체를 끝냈어요','백지복습 다시 하기']:[`data-nu="${q}"`,'이 묶음을 끝냈어요','다음: '+units()[q].n]},
row=k=>{const n=num(k),t=tot(k),ok=n>=t;return `<button class="rw${now()===k?' now':''}${ok?' ok':''}" data-step="${k}"><i>${DN(k)}</i><span><b>${SN[k]}</b><small>${SD[k]}</small></span><span class="${n&&!ok?'pn':''}">${ok?'끝냄':n?n+' / '+t:k==1?'':t+(k?'개 조문':'개 절')}</span></button>`};
function study(){const g=goTxt(),u=unit(),d=live.filter(a=>S.done[a.i]=='o').length;$('stb').innerHTML=`<div><span>외움</span><i><b style="width:${d/live.length*100}%"></b></i><span>${d} / ${live.length}</span></div>`;
$('st').innerHTML=`<button class="big1" ${g[0]}><small>${E(g[1])}</small><b>${E(g[2])}</b></button><div class="sg"><h2>처음 한 번<small>법 전체</small></h2>${HE?'<button class="rw" data-go="intro"><i></i><span><b>이 법이 뭐예요?</b><small>이야기로 먼저 감 잡기</small></span><span></span></button>':''}${ST().filter(k=>k<2).map(row).join('')}</div><div class="sg"><h2>묶음마다 반복</h2><div class="uu"><span><b>${E(u.n)}</b><small>${u.l.length}개 조문, ${units().length}묶음 중 ${ui()+1}번째</small></span><button data-go="range">묶음 바꾸기</button></div>${[2,3,4].map(row).join('')}</div><div style="height:30px"></div>`}
function range(){const c=S.course,can=live.some(a=>rk(a));$('rgv').innerHTML=`<div class="seg w3" style="grid-template-columns:repeat(3,1fr)">${[['sec','절 순서'],['rank','중요도 순서'],['all','법 전체']].map(([k,n])=>`<button data-course="${k}" aria-pressed="${c==k}">${n}</button>`).join('')}</div><p class="note" id="cnote">${c=='sec'?'시간이 넉넉할 때 좋아요. 처음부터 차례로 모두 외워요.':c=='rank'?(can?'시험이 가까울 때 좋아요. 중요한 조문부터 외워요.':'이 법은 아직 중요도가 없어요. 조문 탭에서 조문을 열어 1~3순위를 표시하면 나뉘어요.'):'모든 조문을 한 묶음으로 외워요.'}</p>${units().map((u,i)=>{const d=okn(3,u.l),ok=udone(u);return `<button class="rw${i==ui()?' now':''}${ok?' ok':''}" data-u="${i}"><i>${i+1}</i><span><b>${E(u.n)}</b><small>${u.l.length>1?lab(u.l[0])+'부터 ':''}${u.l.length}개 조문</small></span><span class="${d&&!ok?'pn':''}">${ok?'끝냄':d?d+' / '+u.l.length:''}</span></button>`}).join('')}<div style="height:40px"></div>`}
function lhead(){$('v-list').classList.toggle('in3',IN3);$('lbk').dataset.go=IN3?'study':'laws';$('lbk').textContent=IN3?'‹ 외우기':'‹ 법 목록';$('lh1').textContent=IN3?DN(3)+'단계 '+SN[3]:LN+' 조문';$('lp').textContent=IN3?unit().n+'. 빈칸을 떠올린 뒤 눌러서 확인하세요.':'조문을 누르면 펼쳐져요.'}
function in3(){const u=unit();S.mode='b';Q=$('q').value='';SF=u.c||'';F=u.r!=null?'r'+u.r:'all';shown=new Set;const a=u.l.find(a=>!S.done[a.i])||u.l.find(a=>S.done[a.i]=='x');open=new Set(a?[a.i]:[]);tools();list();save()}
'''+s[j:]
    r("function nxs(){const b=S.course&&num(3)==tot(3)","function nxs(){const b=IN3&&num(3)==tot(3)")
    r("빈칸 끝. 백지복습으로","빈칸 끝. 다음은 백지복습")
    r("pathbar();const nc=","const nc=")
    r(",...(S.course?[['law','법 전체']]:[])]","]")
    r(".slice(0,S.course?2:1)",".slice(0,S.course=='all'?1:2)")
    r("$('dt').textContent=SN[k]","$('dt').textContent=DN(k)+'단계 '+SN[k]")
    r("<button class=\"p yes\" data-go=\"map\">전체 구조 보기</button>","<button class=\"p yes\" data-go=\"study\">외우기로 돌아가기</button>")
    r("장이나 절 이름을 누르면 그 부분만 외울 수 있어요.","장이나 절 이름을 누르면 그 부분 조문만 모아서 보여줘요.")
    r(' 외우기">${cut(s',' 조문 모아보기">${cut(s');r(' 외우기">${cut(c',' 조문 모아보기">${cut(c');r('">외우기</button></h3>','">모아보기</button></h3>')
    # 이동
    r("st=/^step[0124]$/","st=/^step[0124]$/")
    r("v=st>=0?'drill':['laws','intro','map','list']","v=h=='step3'?'list':st>=0?'drill':['laws','intro','map','list','study','range']")
    r("(v=='intro'||!st)){location.hash='map';return}","(v=='intro'||!st)){location.hash='study';return}const was=IN3;IN3=h=='step3';if(IN3)in3();else if(was&&v=='list'){SF='';F='all';S.mode='o';tools();list()}if(v=='study')study();if(v=='range')range();if(v=='list')lhead();const tb=['study','map'].includes(v)||v=='list'&&!IN3;$('tabs').hidden=!tb;document.body.classList.toggle('tb',tb);document.querySelectorAll('#tabs button').forEach(b=>b.dataset.tab==v?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));")
    r("for(const x of['home','laws','intro','map','list','drill'])","for(const x of['home','laws','intro','map','list','drill','study','range'])")
    r("HE&&!S.s0?'intro':'map'","HE&&!S.s0?'intro':'study'")
    r("S.s0=1;MY=0;save();location.hash='map'","S.s0=1;MY=0;save();location.hash='study'")
    r("S.course=d.course;SC={2:'all',4:'all'};save();map();return","S.course=d.course;SC={2:'all',4:'all'};save();range();return")
    r("S.u[S.course]=+d.u;SC={2:'all',4:'all'};save();map();return","S.u[S.course]=+d.u;SC={2:'all',4:'all'};save();location.hash='study';return")
    i=s.index("if(d.step){const k=+d.step;");j=s.index("if(d.op){",i);s=s[:i]+"if(d.step){location.hash='step'+d.step;return}\nif(d.tab){if(d.tab=='list'){SF='';F='all';Q=$('q').value='';S.mode='o';tools();list()}MY=0;J=0;history.replaceState(null,'','#'+d.tab);route();return}\n"+s[j:]
    r("if(S.course=='sec'){S.u.sec=units().findIndex(u=>u.c==d.sf);save()}MY=scrollY;SF=d.sf;","MY=scrollY;SF=d.sf;S.mode='o';")
    r("MY=scrollY;SF='';F='all';Q=$('q').value='';open.add(i);","MY=scrollY;SF='';F='all';S.mode='o';Q=$('q').value='';open.add(i);")
    r("F=='x'?list():one(i);$('a'+i)?.scrollIntoView({block:'nearest'})}","F=='x'?list():one(i);if(IN3){const l=unit().l,p=l.findIndex(a=>a.i==i),o=[...l.slice(p+1),...l.slice(0,p)],n=o.find(a=>!S.done[a.i])||o.find(a=>S.done[a.i]=='x');if(n){open.add(n.i);one(n.i);const e=$('a'+n.i);scrollTo(0,e.getBoundingClientRect().top+scrollY-12);e.querySelector('.h').focus({preventScroll:true})}else if(num(3)==tot(3))scrollTo(0,0)}else $('a'+i)?.scrollIntoView({block:'nearest'})}")
    r("const SEL='[data-ex],","const SEL='[data-tab],[data-ex],")
    r("if(D.length)all();route();","if(D.length)all();if(!h&&'ex'in G){location.replace('#laws');return}route();")
    # 조문 카드 안 설정은 접어두기
    r('<div class="set"><div class="rs"><span>중요도</span>','<details class="rel set" data-set="${a.i}" ${SO.has(a.i)?\'open\':\'\'}><summary>중요도, 메모, 빈칸 편집</summary><div><div class="rs"><span>중요도</span>')
    r("빈칸 편집</button></div>`}</div></div>`}","빈칸 편집</button></div>`}</div></details></div>`}")
    r("function body(a){","const SO=new Set;$('list').addEventListener('toggle',e=>{const i=e.target.dataset.set;if(i)e.target.open?SO.add(+i):SO.delete(+i)},true);\nfunction body(a){")
    r("노란 빈칸을 누르면","파란 빈칸을 누르면")
    r("</svg>밝게'","</svg><span>밝게</span>'");r("</svg>어둡게'","</svg><span>어둡게</span>'")
    i=s.index("$('vw').innerHTML=`");j=s.index("if(hv)horiz();",i)
    s=s[:i]+"""$('vw').innerHTML=`<div class="seg" style="grid-template-columns:repeat(${wideW()?2:3},1fr)">${(wideW()?[['1','가로로'],['v','세로로']]:[['0','번호만'],['1','제목까지'],['v','세로로']]).map(([k,n])=>`<button data-vw="${k}" aria-pressed="${k=='v'?!hv:hv&&(wideW()||!!S.full==(k=='1'))}">${n}</button>`).join('')}</div>`;$('lg').hidden=!live.some(a=>rk(a));\n"""+s[j:]
    r("if(d.view){","if(d.vw){S.view=d.vw=='v'?'v':'h';if(d.vw!='v'&&!wideW())S.full=+d.vw;SEL2=0;save();map();return}\nif(d.view){")
    r("const SEL='[data-tab],","const SEL='[data-vw],[data-tab],")
    r(".sort((x,y)=>(y[0]=='sf')-(x[0]=='sf'))",".filter(x=>x[0]=='all'||x[0]=='sf'||x[0]==F||x[2]&&(x[0]!='r0'||live.some(a=>rk(a)))).sort((x,y)=>(y[0]=='sf')-(x[0]=='sf'))")
    r("${del?'':`<span class=\"rk","${del||!r&&!live.some(a=>rk(a))?'':`<span class=\"rk")
    r('<p class="where"><span class="rk c${rk(a)}">${RN[rk(a)]}</span>','<p class="where">${live.some(a=>rk(a))?`<span class="rk c${rk(a)}">${RN[rk(a)]}</span>`:""}')
    r("'조문을 누르면 바로 열려요. 위 숫자를 누르면 그 순위만 진하게 보여요.'","'조문을 누르면 바로 열려요.'+(live.some(a=>rk(a))?' 위 숫자를 누르면 그 순위만 진하게 보여요.':'')")
    j=s.rindex('</style>');s=s[:j]+open('nav.css',encoding='utf-8').read()+open('toss.css',encoding='utf-8').read()+s[j:]
    s=s.replace('<link rel="stylesheet" href="https://fonts.googleapis.com','<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css"><link rel="stylesheet" href="https://fonts.googleapis.com',1)
    return s
