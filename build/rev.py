# 법 개정 대응: 표시 친 줄마다 글자 지문(S.fp) 저장, 법 열 때 글자 바뀐 줄의 밑줄·형광펜·동그라미 떼고 "개정됨"(S.chg)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("const save=()=>{for(const p of PF)G[p]=S[p];","const save=()=>{try{fpSet()}catch(e){}for(const p of PF)G[p]=S[p];")
    r("S={...structuredClone(base),...get(kof(n))};","S={...structuredClone(base),...get(kof(n))};fpChk();")
    r("S={...base,...d.S};","S={...base,...d.S};fpChk(1);")
    r("""<span class="st">${S.mark[a.i]?""","""<span class="st">${(S.chg||{})[a.i]?'<span class="chg">개정됨</span>':''}${S.mark[a.i]?""")
    r("function more(){",r"""function fpH(x){let h=2166136261;for(let k=0;k<x.length;k++){h^=x.charCodeAt(k);h=Math.imul(h,16777619)}return(h>>>0).toString(36)}
function fpSet(){if(!LF||typeof MP0=='undefined')return;S.fp=S.fp||{};for(const i in S.hl||{}){const a=MP0.get(+i);if(!a)continue;for(const j in S.hl[i]){const x=a.b[j]&&a.b[j].x;if(x==null)continue;S.fp[i]=S.fp[i]||{};if(S.fp[i][j]==null)S.fp[i][j]=fpH(x)}}for(const i in S.fp){for(const j in S.fp[i])if(!(S.hl[i]&&S.hl[i][j]))delete S.fp[i][j];if(!Object.keys(S.fp[i]).length)delete S.fp[i]}}
function fpChk(q){S.fp=S.fp||{};S.chg=S.chg||{};let n=0;for(const i in S.fp){const a=MP0.get(+i);if(!a)continue;for(const j in S.fp[i]){const x=a.b[j]&&a.b[j].x;if(x!=null&&fpH(x)==S.fp[i][j])continue;if(S.hl[i])delete S.hl[i][j];delete S.fp[i][j];if(!S.chg[i])n++;S.chg[i]=1}if(S.hl[i]&&!Object.keys(S.hl[i]).length)delete S.hl[i]}if(n){save();if(!q)setTimeout(()=>chgT(n),300)}}
function chgT(n){let t=$('chgt');if(!t){t=document.createElement('div');t.id='chgt';t.setAttribute('role','status');document.body.append(t)}t.textContent=`법이 개정돼 글자가 바뀐 조문 ${n}개의 밑줄·형광펜·동그라미를 지웠어요. "개정됨" 표시된 조문을 다시 확인하세요.`;t.hidden=false;clearTimeout(t._t);t._t=setTimeout(()=>t.hidden=true,6000);t.onclick=()=>t.hidden=true}
document.addEventListener('click',e=>{const b=e.target.closest('[data-o]');if(!b)return;const i=b.dataset.o;if(S.chg&&S.chg[i])setTimeout(()=>{if(open.has(+i)){delete S.chg[i];save()}},0)});
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.chg{display:inline-block;font-size:11px;font-weight:800;padding:2px 7px;border-radius:999px;background:light-dark(#fff1e6,#3a2414);color:light-dark(#c2410c,#ffb072);margin-right:4px;white-space:nowrap}
#chgt{position:fixed;left:50%;bottom:calc(86px + env(safe-area-inset-bottom));translate:-50% 0;z-index:190;width:min(92vw,480px);padding:12px 16px;border-radius:14px;background:light-dark(#17151c,#f1eff5);color:light-dark(#fff,#17151c);font-size:14px;line-height:1.45;box-shadow:0 6px 24px #0004}
"""+s[j:]
    return s
