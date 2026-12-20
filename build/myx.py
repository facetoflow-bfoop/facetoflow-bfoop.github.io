# 시험 고르기: 가나다순 + "모든 법 보기" → "직접 선택"(법 골라 저장, G.my, EX['직접 선택'])
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("""function exV(){$('exams').innerHTML=[...Object.keys(EX),''].map(x=>{""","""function exV(){$('exams').innerHTML=Object.keys(EX).filter(x=>x!=MYK).sort((a,b)=>a.localeCompare(b,'ko')).map(x=>{""")
    r("""<b>${x||'모든 법 보기'}</b><span>${n}개 법</span></button></li>`}).join('')}""","""<b>${x||'모든 법 보기'}</b><span>${n}개 법</span></button></li>`}).join('')+`<li><button class="go" data-my="1"><b>직접 선택</b><span>${(G.my||[]).length?G.my.length+'개 법':'골라서 저장'}</span></button></li>`}""")
    r("""$('exc').innerHTML=`<p class="exn">${E(EX[G.ex]?G.ex:'모든 법')} · ${sh.length}개 법</p>`""","""$('exc').innerHTML=`<p class="exn">${E(EX[G.ex]?G.ex:'모든 법')} · ${sh.length}개 법${G.ex==MYK?'<button class="myb" data-my="1">법 고르기</button>':''}</p>`""")
    r("function more(){",r"""var MYK='직접 선택';function myE(){const m=(G.my||[]).filter(n=>IDX.some(x=>x.n==n&&!x.up));if(m.length)EX[MYK]=[['직접 고른 법',m]];else delete EX[MYK]}myE();
function myP(){let w=$('myp');if(!w){w=document.createElement('div');w.id='myp';document.body.append(w)}const sel=new Set(G.my||[]),all=IDX.filter(x=>!x.up).map(x=>x.n).sort((a,b)=>al(a).localeCompare(al(b),'ko')),from=document.activeElement;
 w.innerHTML=`<div class="myh"><h2>법 직접 고르기</h2><p>외울 법을 골라 저장하세요. 나중에 법전 화면의 "법 고르기"로 바꿀 수 있어요.</p><input id="myq" type="search" placeholder="법 이름 검색" aria-label="법 이름 검색"><div class="myt"><button data-ma="1">전체 선택</button><button data-ma="0">전체 해제</button></div></div><ul class="myl">${all.map(n=>`<li><label><input type="checkbox" value="${E(n)}"${sel.has(n)?' checked':''}><span>${E(al(n))}${al(n)!=n?`<small>${E(n)}</small>`:''}</span></label></li>`).join('')}</ul><div class="myf"><button data-mc="1">취소</button><button data-ms="1"></button></div>`;w.hidden=false;document.body.classList.add('myo');
 const cb=()=>[...w.querySelectorAll('.myl input')],up=()=>{const n=cb().filter(x=>x.checked).length,b=w.querySelector('[data-ms]');b.textContent=n?`저장 (${n}개)`:'법을 골라 주세요';b.disabled=!n};up();
 const close=()=>{w.hidden=true;w.innerHTML='';document.body.classList.remove('myo');if(from&&from.focus&&document.contains(from))from.focus()};
 w.onchange=up;w.querySelector('#myq').oninput=e=>{const q=e.target.value.replace(/\s/g,'');w.querySelectorAll('.myl li').forEach(li=>li.hidden=!!q&&!li.textContent.replace(/\s/g,'').includes(q))};
 w.onclick=e=>{const t=e.target.closest('button');if(!t)return;if(t.dataset.ma){cb().forEach(x=>{if(!x.closest('li').hidden)x.checked=t.dataset.ma=='1'});up()}else if(t.dataset.mc)close();else if(t.dataset.ms){G.my=cb().filter(x=>x.checked).map(x=>x.value);if($('skip'))G.skip=$('skip').checked;G.ex=MYK;myE();save();close();if(location.hash=='#laws')lawsV();else location.hash='laws'}};
 w.onkeydown=e=>{if(e.key=='Escape')close()};w.querySelector('#myq').focus({preventScroll:true})}
document.addEventListener('click',e=>{if(e.target.closest('[data-my]')){e.preventDefault();myP()}});
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
#myp{position:fixed;inset:0;z-index:180;background:var(--bg);display:flex;flex-direction:column;max-width:720px;margin:0 auto}
body.myo{overflow:hidden}
.myh{padding:18px 20px 10px;border-bottom:1px solid var(--line)}.myh h2{margin:0 0 4px;font-size:20px}.myh p{margin:0 0 10px;font-size:13px;color:var(--sub)}
#myq{width:100%;min-height:44px;border-radius:12px;border:1.5px solid var(--line);background:var(--soft);color:var(--ink);padding:0 12px;font-size:15px}
.myt{display:flex;gap:8px;margin-top:8px}.myt button{flex:1;min-height:40px;border-radius:10px!important;border:1.5px solid var(--line)!important;background:var(--bg)!important;color:var(--ink)!important;font-weight:700;font-size:13px}
.myl{list-style:none;margin:0;padding:6px 12px;overflow:auto;flex:1}.myl label{display:flex;align-items:center;gap:12px;min-height:48px;padding:6px 8px;border-radius:10px;cursor:pointer}
.myl input{width:22px;height:22px;flex:none;accent-color:#3182f6}.myl span{font-weight:600;font-size:15px}.myl small{display:block;font-weight:500;font-size:12px;color:var(--sub)}
.myf{display:flex;gap:8px;padding:12px 16px calc(12px + env(safe-area-inset-bottom));border-top:1px solid var(--line)}.myf button{min-height:50px;border-radius:12px!important;font-weight:800;font-size:15px}
.myf [data-mc]{flex:1;border:1.5px solid var(--line)!important;background:var(--bg)!important;color:var(--ink)!important}.myf [data-ms]{flex:2;border:0!important;background:#3182f6!important;color:#fff!important}.myf [data-ms]:disabled{opacity:.45}
.myb{margin-left:8px;min-height:32px;padding:0 12px;border-radius:999px!important;border:1.5px solid #3182f6!important;background:transparent!important;color:#3182f6!important;font-size:13px;font-weight:700;vertical-align:middle}
"""+s[j:]
    return s
