# 토스식 메뉴: 아래 탭 4개(홈, 법전, 틀린 조문, 전체), 법 화면은 탭 없이 맨 아래 큰 버튼
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    I='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    i=s.index('<nav id="tabs"');j=s.index('</nav>',i)+6
    s=s[:i]+f'''<section id="v-today" hidden><header class="top"><div class="w"><p class="tex" id="tex"></p><h1>오늘도 한 조문씩</h1></div></header><div class="w" id="td"></div></section>
<section id="v-review" hidden><header class="top"><div class="w"><h1>틀린 조문</h1><p>빈칸에서 틀림을 누른 조문을 법마다 모아뒀어요.</p></div></header><div class="w" id="rv"></div></section>
<section id="v-more" hidden><header class="top"><div class="w"><h1>전체</h1></div></header><div class="w" id="mr"></div></section>
<nav id="tabs" aria-label="메뉴" hidden><div><button data-tab="laws">{I}<path d="M5 4.5h10.5A3.500 3.500 0 0 1 19 8v11.500H8.500A3.500 3.500 0 0 1 5 16z M8.500 19.500a2 2 0 0 1 0-4H19"/></svg>법전</button><button data-tab="today">{I}<path d="M4 10.5 12 4l8 6.5V20h-5.5v-5.5h-5V20H4z"/></svg>홈</button><button data-tab="review">{I}<circle cx="12" cy="12" r="8.5"/><path d="m9 9 6 6M15 9l-6 6"/></svg>틀린 조문</button><button data-tab="more">{I}<path d="M4 7h16M4 12h16M4 17h16"/></svg>전체</button></div></nav>'''+s[j:]
    # 시험 고르기 화면, 법전
    r('<section id="v-home"><header class="top"><div class="w"><h1>','<section id="v-home"><header class="top"><div class="w"><button class="back" id="exb" data-go="back">‹ 뒤로</button><h1>')
    r('<button class="back" data-go="">시험 바꾸기</button>','<h1 class="t1">법전</h1><button class="led" id="led" data-led="1"></button><div id="exc"></div>')
    r('<ul class="pick w" id="laws"></ul>','<ul class="pick w" id="laws"></ul><div class="w" id="lhd"></div>')
    r("function lawsV(){","function lawsV0(){$('exc').innerHTML=[...Object.keys(EX),''].map(x=>`<button data-ex=\"${x}\" aria-pressed=\"${(G.ex||'')==x}\">${x||'모든 법'}</button>`).join('');")
    r("if('ex'in d){G.ex=d.ex;save();location.hash='laws';return}","if('ex'in d){G.ex=d.ex;save();if(location.hash=='#laws')lawsV();else location.hash='laws';return}")
    # 뒤로
    r("if('go'in d){if(d.go=='list'){SF='';F='all';","if('go'in d){if(d.go=='back'){const v=document.querySelector('section[id^=v-]:not([hidden])').id.slice(2);location.hash=v=='study'?LT:v=='home'?'more':v=='list'&&RXO?'review':'study';return}if(d.go=='list'){SF='';F='all';S.mode='o';Q=$('q').value='';")
    r('<button class="back" data-go="laws">‹ 법 목록</button><h1 class="ln"></h1><div class="bars" id="stb">','<button class="back" data-go="back">‹ 뒤로</button><h1 class="ln"></h1><div class="bars" id="stb">')
    r('<button class="back" data-go="laws">‹ 법 목록</button><h1><span class="ln"></span> 구조도</h1>','<button class="back" data-go="back">‹ 뒤로</button><h1><span class="ln"></span> 구조도</h1>')
    r("$('lbk').dataset.go=IN3?'study':'laws';$('lbk').textContent=IN3?'‹ 외우기':'‹ 법 목록';","$('lbk').dataset.go=IN3?'study':'back';$('lbk').textContent=IN3?'‹ 외우기':'‹ 뒤로';")
    r("$('lh1').textContent=IN3?DN(3)+'단계 '+SN[3]:LN+' 조문'","$('lh1').textContent=IN3?DN(3)+'단계 '+SN[3]:LN+(F=='x'?' 틀린 조문':' 조문')")
    # 법 화면: 큰 버튼은 맨 아래, 둘러보기 카드
    r('$(\'st\').innerHTML=`<button class="big1" ${g[0]}><small>${E(g[1])}</small><b>${E(g[2])}</b></button>','$(\'st\').innerHTML=`<div class="cta"><button class="big1" ${g[0]}><small>${E(g[1])}</small><b>${E(g[2])}</b></button></div>')
    a=s.index("${HE?'<button class=\"rw\" data-go=\"intro\">");b=s.index("''}",a)+3;s=s[:a]+s[b:]
    r('${[2,3,4].map(row).join(\'\')}</div><div style="height:30px"></div>`','${[2,3,4].map(row).join(\'\')}</div><div class="sg"><h2>둘러보기</h2>${HE?\'<button class="rw" data-go="intro"><i>?</i><span><b>이 법이 뭐예요?</b><small>이야기로 먼저 감 잡기</small></span><span></span></button>\':\'\'}<button class="rw" data-go="map"><i>'+I+'<path d="M9 3h6v5H9zM3 16h5v5H3zM16 16h5v5h-5zM12 8v4M5.500 16v-4h13v4"/></svg></i><span><b>구조도</b><small>장과 절을 한눈에</small></span><span></span></button><button class="rw" data-go="list"><i>'+I+'<path d="M4 6h16M4 12h16M4 18h10"/></svg></i><span><b>조문 전체</b><small>원문 읽기와 검색</small></span><span></span></button></div>`')
    # 화면 이동
    r("['laws','intro','map','list','study','range'].includes(h)?h:'home'","['laws','intro','map','list','study','range','review','more'].includes(h)?h:h==''&&'ex'in G?'today':'home'")
    r("for(const x of['home','laws','intro','map','list','drill','study','range'])","for(const x of['home','laws','intro','map','list','drill','study','range','today','review','more'])")
    r("if(!D.length&&!['home','laws'].includes(v))","if(!D.length&&!['home','laws','today','review','more'].includes(v))")
    r("if(v=='study')study();","if(v=='study')study();if(v=='today')today();if(v=='review')review();if(v=='more')more();$('exb').hidden=!('ex'in G);document.body.classList.toggle('cb',v=='study');if(['today','laws','review','more'].includes(v))LT=h;if(v=='study')RXO=false;")
    r("const tb=['study','map'].includes(v)||v=='list'&&!IN3;","const tb=['today','laws','review','more'].includes(v);")
    r("if(!h&&'ex'in G){location.replace('#laws');return}","")
    i=s.index("if(d.tab){");j=s.index("\n",i)
    s=s[:i]+"if(d.tab){const h=d.tab=='today'?'':d.tab;if(location.hash.slice(1)==h)route();else location.hash=h;return}\nif(d.led){LED=!LED;lawsV();return}\nif(d.hide){const k=K(),h=new Set(hidL());h.has(d.hide)?h.delete(d.hide):h.add(d.hide);G.hid={...G.hid,[k]:[...h]};save();lawsV();return}\nif(d.rx){const n=d.rx;RXO=true;load(n).then(()=>{save();SF='';F='x';S.mode='b';Q=$('q').value='';open=new Set;tools();list();location.hash='list'});return}\nif('th'in d){G.th=d.th;save();if(!G.th)delete document.documentElement.dataset.th;thm();more();return}"+s[j:]
    r("const SEL='[data-vw],","const SEL='[data-led],[data-hide],[data-rx],[data-th],[data-vw],")
    r("addEventListener('hashchange',route);","let LT='',RXO=false;addEventListener('hashchange',route);")
    # 홈, 틀린 조문, 전체
    i=s.index('function lhead(){')
    s=s[:i]+r'''const K=()=>G.ex||'all',SV=(d,w=1.9)=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`,
CATS=[['감정평가',/감정평가/,'#7c5cff','<path d="M3 12V4h8l9 9-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>'],
['관세·무역',/관세|자유무역|대외무역|외국환|환급/,'#0ea5e9','<path d="M3 15h18l-2.5 5h-13zM6 15V9.500h12V15M10 9.500V5h4v4.500"/>'],
['사회보험',/보험|연금|사회보장/,'#06b6d4','<path d="M3 12a9 9 0 0 1 18 0zM12 12v6a2 2 0 0 0 4 0"/>'],
['노동',/근로|노동|최저임금|파견|기간제|직업안정|고용평등|임금채권|산업안전/,'#14b8a6','<path d="M3 19h18M5 16a7 7 0 0 1 14 0zM10 9.500V5.500h4v4"/>'],
['토지·부동산',/토지|부동산|국토|건축|도시|주택|공간정보|개발이익|농지|산지|집합건물|가등기|임대차/,'#22a55b','<path d="M4 11 12 4l8 7v9H4zM9.500 20v-5h5v5"/>'],
['헌법',/헌법/,'#4f46e5','<path d="M7 3h10v18H7zM10 8h4M10 12h4M10 16h2"/>'],
['행정',/행정|국가배상|정보공개|민원|지방자치/,'#3182f6','<path d="M3 9 12 4l9 5M5 10.500V18M9.500 10.500V18M14.500 10.500V18M19 10.500V18M3 20.500h18"/>'],
['형사',/형법|형사/,'#e5484d','<path d="M12 3 5 6v6c0 4.400 3 7.500 7 9 4-1.500 7-4.600 7-9V6z"/>'],
['지식재산',/특허|실용신안|상표|디자인|저작권|발명/,'#e2479b','<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.500 10.900V16h7v-2.100A6 6 0 0 0 12 3z"/>'],
['회계',/회계/,'#64748b','<path d="M6 3h12v18H6zM9 7h6M9 12h1M14 12h1M9 16h1M14 16h1"/>'],
['상사',/상법|어음|수표|상업등기|외부감사|회사/,'#f59e0b','<path d="M3 8h18v12H3zM8 8V5h8v3M3 13h18"/>'],
['세금',/세법|조세|국세|지방세|부가가치|소득세|법인세|상속세|주세|개별소비|종합부동산/,'#f97316','<path d="M6 7l2.500 10L12 9l3.500 8L18 7M5 12.500h14"/>'],
['민사',/민법|민사|가족관계|비송|공탁|채무자|신탁|등기|동산/,'#ff7a45','<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.300 2.700-6 6-6s6 2.700 6 6M16 5a3 3 0 0 1 0 6M21 20c0-2.800-1.700-5-4-5.700"/>'],
['기타',/./,'#8b95a1','<path d="M5 4.500h10.500A3.500 3.500 0 0 1 19 8v11.500H8.500A3.500 3.500 0 0 1 5 16zM8.500 19.500a2 2 0 0 1 0-4H19"/>']],
cat=n=>CATS.find(c=>c[1].test(n)),icon=n=>{const c=cat(n);return `<span class="ic" style="--c:${c[2]}" title="${c[0]}" aria-hidden="true">${SV(c[3])}</span>`};
let LED=false;
const ordL=()=>{const all=[...new Set(EX[G.ex]?EX[G.ex].flatMap(g=>g[1]):IDX.map(x=>x.n))],o=(G.ord||{})[K()]||[];return[...o.filter(n=>all.includes(n)),...all.filter(n=>!o.includes(n))]},hidL=()=>(G.hid||{})[K()]||[];
function lawsV(){const L=ordL(),H=hidL(),sh=L.filter(n=>!H.includes(n)),hd=L.filter(n=>H.includes(n)),b=$('led');
$('exc').innerHTML=`<p class="exn">${E(EX[G.ex]?G.ex:'모든 법')} · ${sh.length}개 법</p>`;b.innerHTML=LED?'완료':SV('<path d="M7 4v16M3.500 7.500 7 4l3.500 3.500M17 20V4M13.500 16.500 17 20l3.500-3.500"/>');b.setAttribute('aria-label',LED?'편집 끝내기':'법 순서 바꾸기, 숨기기');b.classList.toggle('on',LED);$('v-laws').classList.toggle('led-on',LED);
const row=n=>{const x=IDX.find(x=>x.n==n),dn=Math.min(x.c,Object.values(get(kof(n)).done||{}).filter(v=>v=='o').length);return LED?`<li class="ed" data-n="${E(n)}">${icon(n)}<b>${E(al(n))}</b><button class="hb" data-hide="${E(n)}">숨기기</button><span class="dh" role="button" tabindex="0" aria-label="${E(al(n))}, 끌어서 순서 바꾸기. 위아래 화살표 키로도 옮길 수 있어요">${SV('<path d="M5 9h14M5 15h14"/>',2.2)}</span></li>`:`<li><button class="go${dn==x.c?' all':''}" data-law="${E(n)}">${icon(n)}<b>${E(al(n))}${al(n)!=n?`<small>${E(n)}</small>`:''}</b>${dn?`<span class="pg">${dn==x.c?'다 외움!':dn+' / '+x.c}</span>`:`<span>${x.c}개 조문</span>`}</button></li>`};
$('laws').innerHTML=sh.map(row).join('')||'<li class="emp">모든 법을 숨겼어요. 오른쪽 위 편집에서 다시 보이게 할 수 있어요.</li>';
$('lhd').innerHTML=LED?`<p class="hint2">오른쪽 줄 두 개를 끌어서 순서를 바꿔요.</p>`+(hd.length?`<h2 class="hh">숨긴 법 ${hd.length}개</h2><ul class="pick">${hd.map(n=>`<li class="ed">${icon(n)}<b>${E(al(n))}</b><button class="hb sh" data-hide="${E(n)}">보이기</button></li>`).join('')}</ul>`:''):hd.length?`<button class="hl" data-led="1">숨긴 법 ${hd.length}개</button>`:''}
const saveOrd=ul=>{G.ord={...G.ord,[K()]:[...[...ul.children].map(x=>x.dataset.n).filter(Boolean),...hidL()]};save()};
document.addEventListener('pointerdown',e=>{const h=e.target.closest('.dh');if(!h)return;e.preventDefault();const li=h.closest('li'),ul=li.parentNode;let y0=e.clientY;li.classList.add('drag');h.setPointerCapture(e.pointerId);
const mv=ev=>{const y=ev.clientY,sib=[...ul.children].filter(x=>x!=li&&x.dataset.n),idx=sib.filter(s=>{const r=s.getBoundingClientRect();return r.top+r.height/2<y}).length;if(idx!=[...ul.children].indexOf(li)){const t=li.offsetTop;ul.insertBefore(li,sib[idx]||null);y0+=li.offsetTop-t}if(y<90){scrollBy(0,-8);y0+=8}else if(y>innerHeight-110){scrollBy(0,8);y0-=8}li.style.transform=`translateY(${y-y0}px)`},
up=()=>{h.removeEventListener('pointermove',mv);h.removeEventListener('pointerup',up);h.removeEventListener('pointercancel',up);li.style.transform='';li.classList.remove('drag');saveOrd(ul)};
h.addEventListener('pointermove',mv);h.addEventListener('pointerup',up);h.addEventListener('pointercancel',up)});
document.addEventListener('keydown',e=>{const h=e.target.closest?.('.dh');if(!h||!['ArrowUp','ArrowDown'].includes(e.key))return;e.preventDefault();const li=h.closest('li'),ul=li.parentNode;if(e.key=='ArrowUp'&&li.previousElementSibling)ul.insertBefore(li,li.previousElementSibling);if(e.key=='ArrowDown'&&li.nextElementSibling)ul.insertBefore(li.nextElementSibling,li);saveOrd(ul);h.focus()});
const exL=()=>ordL().filter(n=>!hidL().includes(n)),stat=n=>{const x=IDX.find(x=>x.n==n),o=get(kof(n)),v=Object.values(o.done||{});return{n,c:x.c,d:Math.min(x.c,v.filter(v=>v=='o').length),x:v.filter(v=>v=='x').length,any:Object.keys(o).length>0}};
function today(){const st=exL().map(stat),T=st.reduce((a,b)=>a+b.c,0),Dn=st.reduce((a,b)=>a+b.d,0),X=st.reduce((a,b)=>a+b.x,0),act=st.filter(s=>s.any&&s.n!=G.law);$('tex').textContent=EX[G.ex]?G.ex:'모든 법';let c='';
if(IDX.some(x=>x.n==G.law)){if(LF==G.law&&D.length){const g=goTxt(),d=live.filter(a=>S.done[a.i]=='o').length;c+=`<div class="tc"><p class="lb">이어서 외우기</p><h2>${E(al(G.law))}</h2><p>${E(g[1])} · ${E(g[2])}</p><div class="pb"><i style="width:${d/live.length*100}%"></i></div><p class="sm">${d} / ${live.length} 외움</p><div class="two"><button data-law="${E(G.law)}">법 보기</button><button class="pri" ${g[0]}>시작하기</button></div></div>`}else{c+='<div class="tc"><p class="lb">불러오는 중이에요</p></div>';load(G.law).then(()=>{if(!$('v-today').hidden)today()}).catch(()=>{})}}
else c+=`<div class="tc"><p class="lb">처음이세요?</p><h2>외울 법부터 골라요</h2><p>법전에서 하나를 고르면 여기서 이어서 외울 수 있어요.</p><div class="two"><button class="pri" data-tab="laws">법 고르기</button></div></div>`;
c+=`<div class="tc"><p class="lb">${E(EX[G.ex]?G.ex:'모든 법')} 진도</p><div class="sts"><p>외운 조문<b>${Dn.toLocaleString()}개</b></p><p>남은 조문<b>${(T-Dn).toLocaleString()}개</b></p></div></div>`;
if(X)c+=`<div class="tc li"><button class="rw" data-tab="review"><i class="xi">!</i><span><b>틀린 조문 ${X}개</b><small>한 번 더 보면 오래 남아요</small></span><span></span></button></div>`;
if(act.length)c+=`<div class="tc li"><p class="lb">공부 중인 다른 법</p>${act.map(s=>`<button class="rw" data-law="${E(s.n)}">${icon(s.n)}<span><b>${E(al(s.n))}</b><small>${s.d} / ${s.c} 외움</small></span><span></span></button>`).join('')}</div>`;
$('td').innerHTML=c+'<div style="height:20px"></div>'}
function review(){const r=exL().map(stat).filter(s=>s.x);$('rv').innerHTML=r.length?`<div class="tc li">${r.map(s=>`<button class="rw" data-rx="${E(s.n)}"><i class="xi">${s.x}</i><span><b>${E(al(s.n))}</b><small>틀린 조문 ${s.x}개 다시 보기</small></span><span></span></button>`).join('')}</div>`:`<div class="tc"><h2>틀린 조문이 없어요</h2><p>빈칸 넣기에서 틀림을 누르면 여기에 모여요.</p></div>`}
function more(){const t=G.th||'';$('mr').innerHTML=`<div class="tc li"><button class="rw ni" data-go="exam"><span><b>시험 바꾸기</b><small>지금: ${E(EX[G.ex]?G.ex:'모든 법')}</small></span><span></span></button></div><div class="tc"><p class="lb">화면</p><div class="seg" style="grid-template-columns:repeat(3,1fr)">${[['','기기 설정'],['light','밝게'],['dark','어둡게']].map(([k,n])=>`<button data-th="${k}" aria-pressed="${t==k}">${n}</button>`).join('')}</div></div><div class="tc li"><a class="rw ni" href="mailto:facetoflow@naver.com?subject=${encodeURIComponent('조문 암기 오류 신고')}"><span><b>오류 신고</b><small>틀린 조문이나 어색한 빈칸을 알려주세요</small></span><span></span></a></div><div class="tc"><p class="lb">알아두세요</p><p>조문은 법제처 국가법령정보센터에서 가져왔어요. 빈칸과 해설은 이 앱이 만든 학습 자료라 틀릴 수 있어요. 시험별 법 목록은 확인 중인 초안이에요.</p><p class="sm" style="margin-top:12px">FaceToFlow · 데모</p></div><div style="height:20px"></div>`}
'''+s[i:]
    j=s.rindex('</style>');s=s[:j]+r'''
#tabs div{grid-template-columns:repeat(4,1fr)!important;max-width:620px}.top .thm{display:none!important}
#v-laws .sh,#agn,#v-laws .top>.w>p{display:none!important}#v-laws .t1{margin:10px 0 14px}#exc{margin-bottom:4px}
.tex{margin:6px 0 0!important;font-weight:600;color:var(--bl)!important}#v-today .top h1{margin-top:2px}
.tc{display:block;width:100%;box-sizing:border-box;text-align:left;background:var(--card);border-radius:20px!important;padding:20px;margin-top:12px}.tc.li{padding:8px 0}.tc.li .lb{padding:12px 20px 0}
.tc .lb{font-size:14px;color:var(--sub);font-weight:600;margin:0 0 6px}.tc h2{font-size:22px;margin:0 0 6px;line-height:1.35}.tc>p{margin:0;color:var(--sub);font-size:15px}.tc .sm{font-size:14px}
.pb{height:8px;border-radius:99px!important;background:var(--soft);margin:18px 0 8px;overflow:hidden}.pb i{display:block;height:100%;background:var(--bl);border-radius:99px!important}
.two{display:flex;gap:8px;margin-top:18px}.two button{flex:1;min-height:54px;border-radius:14px!important;background:var(--soft);font-weight:700;font-size:16px;color:var(--ink)}.two .pri{background:var(--bl);color:#fff}
.sts{display:grid;grid-template-columns:1fr 1fr;gap:10px}.sts p{margin:0;background:var(--soft);border-radius:14px!important;padding:12px 14px;font-size:14px;color:var(--sub);display:flex;flex-direction:column;gap:6px}.sts b{font-family:var(--pen);font-weight:400;font-size:30px;line-height:1;color:var(--r2)}
.rw.ni{grid-template-columns:minmax(0,1fr) auto auto!important}a.rw{display:grid;color:inherit;text-decoration:none}.rw>i svg{width:18px;height:18px}.rw .xi{background:light-dark(#ffeceb,#3a1f22)!important;color:var(--r1)}
.cta{position:fixed;left:0;right:0;bottom:0;z-index:15;padding:16px 20px calc(16px + env(safe-area-inset-bottom,0px));background:linear-gradient(to bottom,transparent,var(--bg) 30%)}.cta .big1{max-width:680px;margin:0 auto!important}
body.cb{padding-bottom:140px}#v-laws .top .w{position:relative}#led{position:absolute;right:12px;top:10px;min-width:44px;height:44px;display:grid;place-items:center;border-radius:12px!important;color:var(--sub);font-weight:700;font-size:16px}#led svg{width:22px;height:22px}#led.on{color:var(--bl);padding:0 10px}
#exc{display:block!important;margin:0}.exn{margin:0!important;color:var(--sub)!important;font-size:15px}#v-laws .t1{margin:10px 0 4px!important}
.ic{flex:none;width:40px;height:40px;border-radius:12px!important;display:grid;place-items:center;color:var(--c);background:color-mix(in srgb,var(--c) 15%,transparent);margin-right:14px}.ic svg{width:22px;height:22px}.rw .ic{width:34px;height:34px;margin:0}.rw .ic svg{width:19px;height:19px}
.pick li.ed{display:flex;align-items:center;gap:6px;min-height:66px;padding:0 6px 0 20px;background:var(--card);touch-action:pan-y}.pick li.ed .ic{margin-right:8px}.pick li.ed b{flex:1;font-size:17px;font-weight:600;min-width:0}
.pick li.ed .hb{padding:0 12px!important;min-height:36px!important;border-radius:10px!important;background:var(--soft)!important;color:var(--sub)!important;font-weight:600;font-size:14px;flex:none}.pick li.ed .hb.sh{color:var(--bl)!important}.pick .hb::after{content:none!important}.pick li.ed .hb{width:auto!important}.pick li.ed{user-select:none;-webkit-user-select:none}.pick .ic,.pick .go .ic{flex:none!important;color:var(--c)!important;background:color-mix(in srgb,var(--c) 15%,transparent)!important;padding:0!important;margin:0 14px 0 0!important;border-radius:12px!important}.pick li.ed .ic{margin-right:8px!important}.pick .go .ic+b{margin-right:8px}.pick .go{padding-top:12px!important;padding-bottom:12px!important}
.dh{flex:none;width:44px;height:44px;display:grid;place-items:center;color:var(--sub);cursor:grab;touch-action:none}.dh svg{width:22px;height:22px}
.pick li.drag{position:relative;z-index:5;box-shadow:0 10px 28px #00000033;border-radius:14px!important;cursor:grabbing}
.hh{font-size:14px;color:var(--sub);margin:24px 4px 8px;font-weight:600}.hl{display:block;margin:16px auto 30px;color:var(--sub);font-size:15px;min-height:44px;text-decoration:underline}.hint2{color:var(--sub);font-size:14px;margin:12px 4px 0}.pick .emp{padding:20px;color:var(--sub)}
.end>h2,.end>p.note:first-of-type,.end>.act{display:none!important}#v-home .back[hidden]{display:none}
'''+s[j:]
    return s
