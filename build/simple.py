# 간단 버전: 시험 고르기 -> 법 목록 -> 마인드맵 (조문은 마인드맵에서 눌러서)
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    r("v=h=='step3'?'list':st>=0?'drill':['laws','intro','map','list','study','range','review','more'].includes(h)?h:h==''&&'ex'in G?'today':'home';",
      "v=h=='step3'||st>=0?'x':['laws','map','list'].includes(h)?h:h==''&&'ex'in G&&G.skip?'laws':'home';if(v=='x'||['intro','study','range','review','more','today'].includes(h)){location.replace('#laws');return}if(v=='home')$('skip').checked=!!G.skip;")
    r("location.hash=HE&&!S.s0?'intro':'study'","location.hash='map'")
    r("location.hash=v=='study'?LT:v=='home'?'more':v=='list'&&RXO?'review':'study';","location.hash=v=='list'?'map':'laws';")
    r("const tb=['today','laws','review','more'].includes(v);","const tb=false;")
    r("if('ex'in d){G.ex=d.ex;","if('ex'in d){G.skip=$('skip').checked;G.ex=d.ex;")
    r("[['0','번호만'],['1','제목까지'],['v','세로로']]","[['0','번호만'],['1','제목까지']]")
    r("<div class=\"seg\" style=\"grid-template-columns:repeat(${wideW()?2:3},1fr)\">","<div class=\"seg\" style=\"grid-template-columns:repeat(2,1fr)${wideW()?';display:none':''}\">")
    r("function map(){const hv=S.view!='v';","function map(){S.view='h';const hv=true;")
    r('<ul class="pick w" id="exams"></ul>','<ul class="pick w" id="exams"></ul><div class="w"><label class="skip"><input type="checkbox" id="skip">다음부터 이 화면 건너뛰기</label></div>')
    r('<h1 class="t1">법전</h1>','<button class="back" data-go="exam">‹ 시험 바꾸기</button><h1 class="t1">법전</h1>')
    r('<button class="back" id="exb" data-go="back">‹ 뒤로</button>','<button class="back" id="exb" data-go="laws">‹ 법 목록</button>')
    r('<button class="back" data-go="back">‹ 뒤로</button><h1><span class="ln"></span> 구조도</h1>','<button class="back" data-go="laws">‹ 법 목록</button><h1 class="ln"></h1>')
    r("$('lbk').dataset.go=IN3?'study':'back';$('lbk').textContent=IN3?'‹ 외우기':'‹ 뒤로';","$('lbk').dataset.go='map';$('lbk').textContent='‹ 마인드맵';")
    j=s.rindex('</style>');s=s[:j]+'''
#lg,#hd,#hint,#v-map .ctl .mo{display:none!important}#v-laws .top .back{display:inline-flex!important;margin-top:4px}#v-laws .top .w{padding-top:2px}#led{top:52px!important}
.skip{display:flex;align-items:center;gap:10px;min-height:52px;margin:14px 4px 40px;font-size:16px;color:var(--sub);cursor:pointer}.skip input{width:22px;height:22px;accent-color:var(--bl)}
#v-list .act .p,#v-list details.set,#chips{display:none!important}
'''+s[j:]
    return s
