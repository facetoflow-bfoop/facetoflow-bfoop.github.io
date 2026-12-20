# 마인드맵: 중요도 전체 초기화 버튼 + 화면맞춤/기본 버튼
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("z=Math.min(2.5,Math.max(.35,z));","z=Math.min(2.5,Math.max(.1,z));")
    r("$('zr').hidden=Math.abs(z-1)<.03};","$('zr').hidden=true;zlb()};")
    r("for(const k of['rfM','rfL']){const e=$(k);if(e)e.innerHTML=h}","for(const k of['rfM','rfL']){const e=$(k);if(e)e.innerHTML=k=='rfM'?h.replace(/<\\/div>$/,'<button class=\"rkx\" data-rkx=\"\">초기화</button></div><button class=\"zf\" id=\"zf\" data-zf=\"\"></button>'):h}zlb()")
    r("[data-rf],","[data-rf],[data-rkx],[data-zf],")
    r("if(d.rf){",r"""if('rkx'in d){cfm('모든 중요도를 초기화하시겠어요?','이 법의 1·2·3순위 표시가 모두 없어져요.',()=>{S.rank={};for(const a of D)if(a.r)S.rank[a.i]=0;S.rf=[];save();map()},t);return} if('zf'in d){zfit();return} if(d.rf){""")
    r("function rfb(){",r"""function zlb(){const b=$('zf');if(b){const on=Math.abs(ZM-1)>.03;b.textContent=on?'기본':'화면맞춤';b.setAttribute('aria-pressed',on);b.setAttribute('aria-label',on?'원래 크기로 되돌리기':'구조도 전체를 화면에 맞추기')}}
function zfit(){const hs=$('hs'),hz=hs.querySelector('.hz');if(hs.hidden||!hz)return;const R=hs.getBoundingClientRect();if(Math.abs(ZM-1)>.03){zset(1,R.left+R.width/2,Math.max(R.top,0));return}
const b=hz.getBoundingClientRect(),w=b.width/ZM,h=b.height/ZM,tb=($('tabs')||{}).offsetHeight||0,top=12,av=innerHeight-tb-top-12;let z=Math.min(1,(hs.clientWidth-4)/w,av/h);z=Math.max(.1,z);
ZM=z;hs.style.setProperty('--z',z);hs.scrollLeft=0;scrollBy(0,hs.getBoundingClientRect().top-top);zlb()}
function rfb(){""")
    j=s.rindex('</style>');s=s[:j]+"""
#rfM{display:flex;align-items:center;gap:8px}#rfM>div{flex:1;min-width:0}
.rfb .rkx{color:var(--sub)!important;border-style:dashed!important}
.zf{flex:none;min-height:38px;padding:0 14px;border-radius:10px!important;border:1.5px solid var(--ink)!important;background:var(--card)!important;color:var(--ink)!important;font-size:14px;font-weight:700;white-space:nowrap}
.zf[aria-pressed=true]{background:var(--ink)!important;color:var(--card)!important}
#mw:has(#hs[hidden]) .zf{display:none}.zr{display:none!important}
"""+s[j:]
    return s
