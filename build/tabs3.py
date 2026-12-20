# 상시 탭 3개: 법전 / 조문 / 마인드맵 (지금 보는 법과 연동)
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    I='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    i=s.index('<nav id="tabs"');j=s.index('</nav>',i)+6
    s=s[:i]+f'<nav id="tabs" aria-label="메뉴" hidden><div><button data-tab="laws">{I}<path d="M5 4.5h10.5A3.5 3.5 0 0 1 19 8v11.5H8.5A3.5 3.5 0 0 1 5 16zM8.5 19.5a2 2 0 0 1 0-4H19"/></svg>법전</button><button data-tab="mm">{I}<path d="M9 3h6v5H9zM3 16h5v5H3zM16 16h5v5h-5zM12 8v4M5.5 16v-4h13v4"/></svg>마인드맵</button><button data-tab="jo">{I}<path d="M4 6h16M4 12h16M4 18h10"/></svg>조문</button><button data-tab="bk">{I}<path d="M4 7h4M11 7h9M4 12h9M16 12h4M4 17h3M10 17h10"/><path d="M8.5 5.5h2v3h-2zM13.5 10.5h2v3h-2z"/></svg>빈칸</button><button data-tab="more">{I}<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>설정</button></div><p id="tlaw"></p></nav>'+s[j:]
    r("const tb=false;","const tb=['laws','pick','map','list','more'].includes(v),TK=v=='list'?(S.mode=='b'?'bk':'jo'):v=='map'?'mm':v=='more'?'more':v=='laws'||v=='pick'?'laws':'';$('tlaw').textContent='';document.querySelectorAll('#tabs [data-tab=jo],#tabs [data-tab=mm],#tabs [data-tab=bk]').forEach(b=>b.classList.toggle('off',!IDX.some(x=>x.n==G.law)));")
    r("b.dataset.tab==v?","b.dataset.tab==TK?")
    r("if(d.tab){const h=d.tab=='today'?'':d.tab;if(location.hash.slice(1)==h)route();else location.hash=h;return}",
      "if(d.tab){const k=d.tab;if(k=='laws'||k=='more'){location.hash=k;return}if(!IDX.some(x=>x.n==G.law)){location.hash='laws';$('lst').textContent='먼저 법을 하나 골라 주세요.';return}const inL=location.hash=='#list'&&!IN3&&LF==G.law,go=()=>{if(k=='jo'||k=='bk'){const m=k=='bk'?'b':(S.mode=='s'&&inL?'s':'o');if(inL){if(S.mode==m)return;let an=null,y=0;for(const e of document.querySelectorAll('#list article.a')){const r=e.getBoundingClientRect();if(r.bottom>90){an=e.id;y=r.top;break}}S.mode=m;shown=new Set;edit=0;tools();list();save();lhead();document.querySelectorAll('#tabs button').forEach(b=>b.dataset.tab==k?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));const e=an&&$(an);if(e)scrollBy(0,e.getBoundingClientRect().top-y);return}LFROM='pick';S.mode=m;SF='';F='all';Q=$('q').value='';open=new Set;shown=new Set;edit=0;tools();list();save();if(location.hash=='#list')route();else location.hash='list'}else location.hash='map'};if(LF==G.law&&D.length)go();else load(G.law).then(go).catch(()=>{});return}")
    r("<h1>전체</h1>","<h1>설정</h1>")
    r("['laws','map','list','pick'].includes(h)?h","['laws','map','list','pick','more'].includes(h)?h")
    r("['intro','study','range','review','more','today'].includes(h)","['intro','study','range','review','today'].includes(h)")
    r("m.textContent=o;save();location.hash='pick'","m.textContent='';save();location.hash='pick'")
    j=s.rindex('</style>');s=s[:j]+'''
#tabs div{grid-template-columns:repeat(5,1fr)!important;max-width:620px}#tabs button{white-space:nowrap;min-width:0}#tabs .off{opacity:.4}#tlaw{display:none}
body.tb .zr{bottom:calc(76px + env(safe-area-inset-bottom,0px))}#lst:not(:empty){display:block;color:var(--bl);font-weight:600}
'''+s[j:]
    return s
