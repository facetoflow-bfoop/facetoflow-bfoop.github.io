# 시험 아이콘, 가나다순, 법 고른 뒤 학습 방식 고르기
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    r('<ul class="pick w" id="exams"></ul><div class="w"><label class="skip"><input type="checkbox" id="skip">다음부터 이 화면 건너뛰기</label></div>','<div class="w"><label class="skip"><input type="checkbox" id="skip">다음부터 이 화면 건너뛰기</label></div><ul class="pick w" id="exams"></ul>')
    r("all=[...new Set(EX[G.ex]?EX[G.ex].flatMap(g=>g[1]):IDX.map(x=>x.n))]","all=[...new Set(EX[G.ex]?EX[G.ex].flatMap(g=>g[1]):IDX.map(x=>x.n))].sort((a,b)=>al(a).localeCompare(al(b),'ko'))")
    r('<p class="hint2">오른쪽 줄 두 개를 끌어서 순서를 바꿔요.</p>','<p class="hint2">오른쪽 줄 두 개를 끌어서 순서를 바꿔요.</p><button class="hl" data-az="1">가나다순으로 되돌리기</button>')
    r("save();location.hash='map'}","save();location.hash='pick'}")
    r("if(d.t){","if(d.t){LFROM='map';")
    r("LN+(F=='x'?' 틀린 조문':' 조문')","LN+(S.mode=='b'?' 빈칸':' 조문')")
    r("'조문을 누르면 펼쳐져요.'","(S.mode=='b'?'조문을 펼쳐 파란 칸을 떠올린 뒤 눌러서 확인하세요.':'조문을 누르면 펼쳐져요.')")
    r("for(const x of['home','laws','intro','map','list','drill','study','range','today','review','more'])","for(const x of['home','laws','intro','map','list','drill','study','range','today','review','more','pick'])")
    r("['laws','map','list'].includes(h)","['laws','map','list','pick'].includes(h)")
    r("$('lbk').dataset.go='map';$('lbk').textContent='‹ 마인드맵';","$('lbk').dataset.go=LFROM;$('lbk').textContent='‹ 뒤로';")
    r('<button class="back" data-go="laws">‹ 법 목록</button><h1 class="ln"></h1>','<button class="back" data-go="pick">‹ 뒤로</button><h1 class="ln"></h1>')
    r("if(v=='laws')lawsV();","if(v=='laws')lawsV();if(v=='pick')pickV();if(v=='home')exV();")
    r("if(d.tab){","if(d.pm){if(d.pm=='map'){location.hash='map';return}LFROM='pick';S.mode=d.pm;SF='';F='all';Q=$('q').value='';open=new Set;shown=new Set;edit=0;tools();list();save();location.hash='list';return}\nif('az'in d){const o={...G.ord};delete o[K()];G.ord=o;save();lawsV();return}\nif(d.tab){")
    r("const SEL='[data-led],","const SEL='[data-pm],[data-az],[data-led],")
    i=s.index('<section id="v-map"')
    s=s[:i]+'<section id="v-pick" hidden><header class="top"><div class="w"><button class="back" data-go="laws">‹ 법 목록</button><h1 class="ln"></h1><p id="pks"></p></div></header><div class="w" id="pk"></div></section>\n'+s[i:]
    i=s.index('function lhead(){')
    s=s[:i]+r'''let LFROM='pick';
const EXI={'감정평가사':['#7c5cff','<path d="M3 12V4h8l9 9-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>'],'공인노무사':['#14b8a6','<path d="M3 19h18M5 16a7 7 0 0 1 14 0zM10 9.500V5.500h4v4"/>'],'세무사':['#f97316','<path d="M6 7l2.500 10L12 9l3.500 8L18 7M5 12.500h14"/>'],'공인회계사':['#64748b','<path d="M6 3h12v18H6zM9 7h6M9 12h1M14 12h1M9 16h1M14 16h1"/>'],'변리사':['#e2479b','<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.500 10.900V16h7v-2.100A6 6 0 0 0 12 3z"/>'],'법무사':['#4f46e5','<path d="M7 3h10v18H7zM10 8h4M10 12h4M10 16h2"/>'],'관세사':['#0ea5e9','<path d="M3 15h18l-2.500 5h-13zM6 15V9.500h12V15M10 9.500V5h4v4.500"/>'],'변호사':['#3182f6','<path d="M12 4v16M7 20h10M5 7.500h14M5 7.500 2.500 13a2.500 2.500 0 0 0 5 0zM19 7.500 16.500 13a2.500 2.500 0 0 0 5 0z"/>'],'':['#8b95a1','<path d="M5 4.500h10.500A3.500 3.500 0 0 1 19 8v11.500H8.500A3.500 3.500 0 0 1 5 16zM8.500 19.500a2 2 0 0 1 0-4H19"/>']};
function exV(){$('exams').innerHTML=[...Object.keys(EX),''].map(x=>{const c=EXI[x]||EXI[''],n=x?[...new Set(EX[x].flatMap(g=>g[1]))].length:IDX.length;return `<li><button class="go" data-ex="${x}"><span class="ic" style="--c:${c[0]}" aria-hidden="true">${SV(c[1])}</span><b>${x||'모든 법 보기'}</b><span>${n}개 법</span></button></li>`}).join('')}
function pickV(){const nc=new Set(D.map(a=>a.p+a.c)).size,ns=new Set(D.filter(a=>a.s).map(sec)).size,kb=live.reduce((n,a)=>n+a.b.reduce((m,b,j)=>m+(b.f?0:ks(a,j).length),0),0);
$('pks').textContent=`${PTS.length?PTS.length+'편 ':''}${nc}장${ns?' '+ns+'절':''}, 조문 ${live.length}개`;
$('pk').innerHTML=[['o','조문','학습','원문을 차례로 읽으며 내용을 익혀요','<path d="M4 6h16M4 12h16M4 18h10"/>'],['map','마인드맵','구조 암기','장과 절, 조문 번호의 뼈대를 한눈에 외워요','<path d="M9 3h6v5H9zM3 16h5v5H3zM16 16h5v5h-5zM12 8v4M5.500 16v-4h13v4"/>'],['b','빈칸','키워드 암기',`핵심 단어 ${kb.toLocaleString()}개를 가리고 떠올려요`,'<path d="M4 7h4M11 7h9M4 12h9M16 12h4M4 17h3M10 17h10"/><path d="M8.500 5.500h2v3h-2zM13.500 10.500h2v3h-2z"/>']].map(([k,t,u,d,ic])=>`<button class="pc" data-pm="${k}"><span class="pi" aria-hidden="true">${SV(ic)}</span><span class="pt"><b>${t}<em>${u}</em></b><small>${d}</small></span></button>`).join('')}
'''+s[i:]
    r("$('exams').innerHTML=Object.keys(EX)","void Object.keys(EX)")
    j=s.rindex('</style>');s=s[:j]+'''
#v-home .skip{margin:2px 4px 8px}#v-list .tool{display:none!important}
.pc{display:flex;align-items:center;gap:16px;width:100%;box-sizing:border-box;text-align:left;background:var(--card);border-radius:20px!important;padding:20px;margin-top:12px;min-height:100px;color:var(--ink)}.pc::after{content:"";flex:none;width:9px;height:9px;border:solid var(--sub);border-width:2px 2px 0 0;rotate:45deg;margin:0 6px 0 auto;opacity:.6}
.pi{flex:none;width:54px;height:54px;border-radius:16px!important;display:grid;place-items:center;background:var(--hl);color:var(--bl)}.pi svg{width:27px;height:27px}.pt{min-width:0}.pc b{display:block;font-size:20px;font-weight:700}.pc em{font-style:normal;font-size:14px;font-weight:600;color:var(--bl);margin-left:8px}.pc small{display:block;font-size:15px;color:var(--sub);margin-top:3px;line-height:1.4}
'''+s[j:]
    return s
