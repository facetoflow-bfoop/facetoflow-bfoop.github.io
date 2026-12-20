# 조문 화면: 밑줄·형광펜·동그라미·실행취소·초기화를 오른쪽에 떠 있는 세로 막대로(지금 보고 있는 펼친 조문에 적용)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("`<div class=\"pnt\">${S.mode=='b'?","`<div class=\"pnt pjo${S.mode=='b'?' pbk':''}\">${S.mode=='b'?")
    r("function more(){",r"""const PSEL=()=>S.mode=='b'?'.pnt .kmo [data-bk],.pnt [data-mz]':'.pnt .kmo [data-km],.pnb,.pcl',PRK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7"/></svg>',PRU='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/></svg>',PRC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h18"/><path d="M8 6V4h8v2"/><path d="M6 6l1 14h10l1-14"/></svg>';
let PRA=null;
function prlT(){const v=$('v-list');if(!v||v.hidden||S.mode=='s')return null;const H=innerHeight-(($('tabs')||{}).offsetHeight||0);let best=null,bv=60;
 document.querySelectorAll('#list .pnt').forEach(p=>{const a=p.closest('[id^="a"]');if(!a)return;const r=a.getBoundingClientRect(),o=Math.min(r.bottom,H)-Math.max(r.top,0);if(o>bv){bv=o;best=a}});return best}
function prlS(){let w=$('prl');if(!w){w=document.createElement('div');w.id='prl';w.className='prl';w.setAttribute('role','toolbar');w.setAttribute('aria-label','펜 도구');document.body.append(w);
  w.addEventListener('click',e=>{const b=e.target.closest('[data-rpi]');if(!b||!PRA||!document.contains(PRA))return;let t=PRA.querySelectorAll(PSEL())[+b.dataset.rpi];if(t&&t.dataset.km=='1'&&S.kw)t=PRA.querySelector('.pnt .kmo [data-km="0"]');if(t&&!t.disabled){t.click();setTimeout(prlS,60)}})}
 const a=prlT();document.body.classList.toggle('prl-on',!!a);document.querySelectorAll('.prt').forEach(e=>{if(e!==a)e.classList.remove('prt')});if(a)a.classList.add('prt');if(!a){w.hidden=true;PRA=null;return}w.hidden=false;
 const bs=[...a.querySelectorAll(PSEL())],key=S.mode+a.id+bs.map(b=>b.getAttribute('aria-pressed')+b.disabled).join();if(PRA===a&&w.dataset.k==key)return;PRA=a;w.dataset.k=key;
 w.innerHTML=bs.map((b,k)=>{const pc=b.classList.contains('pcl'),km=b.dataset.km!=null,bk=b.dataset.bk!=null,mz=b.dataset.mz!=null,ic=mz?PRK+'<small>외움</small>':pc?(b.dataset.pundo!=null?PRU:PRC):b.innerHTML;return `<button class="prb${pc?' prx':''}${km||bk?' prk':''}${(km&&b.dataset.km=='0')||(bk&&b.dataset.bk=='f')?' prk2':''}${mz?' prm':''}" data-rpi="${k}" aria-label="${km?'키워드 '+b.textContent:bk?'빈칸 '+b.textContent:mz?'외웠어요':(b.getAttribute('aria-label')||'')}" ${b.hasAttribute('aria-pressed')?`aria-pressed="${b.getAttribute('aria-pressed')}"`:''} ${b.disabled?'disabled':''}>${ic}</button>`}).join('')}
addEventListener('scroll',()=>prlS(),{passive:true});addEventListener('resize',()=>prlS());document.addEventListener('click',()=>setTimeout(prlS,80));setInterval(prlS,600);{let q=0;const L=document.getElementById('list');if(L)new MutationObserver(()=>{if(!q){q=1;requestAnimationFrame(()=>{q=0;prlS()})}}).observe(L,{childList:true,subtree:true})}
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.prl{position:fixed;right:8px;top:50%;translate:0 -50%;z-index:60;display:flex;flex-direction:column;gap:6px;padding:6px;border-radius:16px;background:var(--card);border:1px solid var(--line);box-shadow:0 6px 20px #0002}
.prl[hidden]{display:none}
.prt{outline:1.5px solid #3182f6;outline-offset:-1.5px}
.prb{width:42px;height:42px;display:grid;place-items:center;border-radius:12px!important;border:0!important;background:transparent!important;color:var(--ink)!important;padding:0}
.prb svg{width:22px;height:22px}.prb .pci{font-size:13px}
.prb[aria-pressed=true]{background:#3182f6!important;color:#fff!important}
.prb:disabled{opacity:.3}.prx{border-top:1px solid var(--line)!important;border-radius:0 0 12px 12px!important}
.prb.prx+.prb.prx{border-top:0!important}
.pjo,.pjo:not(.pbk)~.pnh{display:none!important}
.prm{height:48px;flex-direction:column;gap:0}.prm small{font-size:11px;font-weight:700;line-height:1}.prm svg{width:20px;height:20px}
.prm[aria-pressed=true]{background:var(--ok,#3182f6)!important}
body.pen .lx{touch-action:none;-webkit-user-select:none;user-select:none}
.prk{height:32px;font-size:13px;font-weight:700}.prk2{margin-bottom:4px;border-bottom:1px solid var(--line)!important;border-radius:12px 12px 0 0!important}
@media (max-width:820px){body.prl-on #list .bd>.l,body.prl-on #list .bd>.dzl{margin-right:44px}}
"""+s[j:]
    return s
