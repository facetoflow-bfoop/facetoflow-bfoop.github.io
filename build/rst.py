# 설정: 기록 초기화(밑줄·형광펜·동그라미·중요도·외웠어요·메모 개별 / 전체, 이 법만·모든 법)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("${bakset()}${tutset()}","${bakset()}${rstset()}${tutset()}")
    r("function more(){",r"""const RSI=[['u','밑줄'],['h','형광펜'],['c','동그라미'],['rank','중요도'],['done','외웠어요'],['memo','메모']];let RSC='all';
function rstset(){const lw=G.law&&IDX.some(x=>x.n==G.law);if(!lw)RSC='all';return `<div class="tc rst"><p class="lb">기록 초기화</p>${lw?`<div class="seg" style="grid-template-columns:1fr 1fr"><button data-rsc="law" aria-pressed="${RSC=='law'}">${E(al(G.law))}만</button><button data-rsc="all" aria-pressed="${RSC=='all'}">모든 법</button></div>`:''}<div class="rsg">${RSI.map(([k,n])=>`<button data-rs="${k}">${n}</button>`).join('')}</div><button class="rsa" data-rs="*">전체 초기화</button><p class="sm">지운 기록은 되돌릴 수 없어요. 걱정되면 먼저 위에서 내보내기를 해 두세요.</p></div>`}
function rsDo(k){save();const ks=RSC=='law'&&G.law?[kof(G.law)]:bKeys().filter(x=>x!='jomun-ui');for(const key of ks){const o=get(key);if(!o||typeof o!='object')continue;
 const hl=t=>{for(const i of Object.keys(o.hl||{})){const A=o.hl[i];for(const j of Object.keys(A)){A[j]=A[j].filter(m=>m[2]!=t);if(!A[j].length)delete A[j]}if(!Object.keys(A).length)delete o.hl[i]}};
 if(k=='*'){o.hl={};o.rank={};o.done={};o.memo={};o.bl={};o.mark={};o.dzc={};o.rd={};o.s2={};o.s4={};o.w={}}else if('uhc'.includes(k))hl(k);else o[k]={};
 try{localStorage.setItem(key,JSON.stringify(o))}catch(e){}}location.hash='more';location.reload()}
document.addEventListener('click',e=>{const c=e.target.closest('[data-rsc]');if(c){RSC=c.dataset.rsc;c.parentElement.querySelectorAll('[data-rsc]').forEach(x=>x.setAttribute('aria-pressed',String(x==c)));return}
 const b=e.target.closest('[data-rs]');if(!b)return;const k=b.dataset.rs,n=k=='*'?'모든 기록':(RSI.find(x=>x[0]==k)||[])[1],w=RSC=='law'&&G.law?al(G.law):'모든 법';
 cfm(`${n} 초기화할까요?`,`${w}의 ${k=='*'?'밑줄·형광펜·동그라미·중요도·외웠어요·메모가 모두':n+' 기록이'} 지워져요. 되돌릴 수 없어요.`,()=>rsDo(k),b)});
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.rst .seg{margin-bottom:10px}.rsg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.rsg button,.rsa{min-height:44px;border-radius:12px!important;font-size:14px;font-weight:700;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--ink)!important}
.rsa{width:100%;margin:10px 0 8px;border-color:light-dark(#d92d20,#ff8a80)!important;color:light-dark(#d92d20,#ff8a80)!important}
"""+s[j:]
    return s
