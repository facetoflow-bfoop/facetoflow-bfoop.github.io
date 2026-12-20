# 스킨 고르기(기본/명조/다크): 첫 화면(시험 고르기)과 설정. G.skin a/b/c, 화면(기기/밝게/어둡게) 칸을 대신함
import re
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    # CSS 안의 고정 파랑 → 스킨 강조색 변수
    out=[];k=0
    for m in re.finditer(r'<style[^>]*>.*?</style>',s,re.S):
        out.append(s[k:m.start()]);out.append(m.group(0).replace('#3182f6','var(--acc)'));k=m.end()
    out.append(s[k:]);s=''.join(out)
    r("""<div class="tc"><p class="lb">화면</p><div class="seg" style="grid-template-columns:repeat(3,1fr)">${[['','기기 설정'],['light','밝게'],['dark','어둡게']].map(([k,n])=>`<button data-th="${k}" aria-pressed="${t==k}">${n}</button>`).join('')}</div></div>""","""<div class="tc"><p class="lb">스킨</p>${skPick()}</div>""")
    r("""다음부터 이 화면 건너뛰기</label></div>""","""다음부터 이 화면 건너뛰기</label></div><div class="w skh"><p class="skt">스킨</p><div id="skh"></div></div>""")
    r("""골라서 저장'}</span></button></li>`}""","""골라서 저장'}</span></button></li>`;skU()}""")
    r("function more(){",r"""const SKN=[['a','기본'],['b','명조'],['c','다크']];
function skCur(){return G.skin||(matchMedia('(prefers-color-scheme:dark)').matches&&G.th!='light'||G.th=='dark'?'c':'a')}
function skPick(){const c=skCur();return `<div class="skp">${SKN.map(([k,n])=>`<button data-skn="${k}" aria-pressed="${c==k}" class="sk-${k}"><span class="skv" aria-hidden="true"><i></i><b>가나다</b><i></i></span><small>${n}</small></button>`).join('')}</div>`}
function skU(){const h=document.getElementById('skh');if(h)h.innerHTML=skPick()}
function skA(){const d=document.documentElement,k=G.skin;if(!k)return;d.dataset.skin=k;G.th=k=='c'?'dark':'light';d.dataset.th=G.th;if(k=='b'&&!document.getElementById('skf')){const l=document.createElement('link');l.id='skf';l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@500;600;700;800&display=swap';document.head.append(l)}try{thm()}catch(e){}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-skn]');if(!b)return;G.skin=b.dataset.skn;save();skA();document.querySelectorAll('.skp').forEach(p=>p.querySelectorAll('[data-skn]').forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.skn==G.skin))))});
setTimeout(skA,0);
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
:root{--acc:#3182f6}
:root[data-skin=b]{color-scheme:light;--bg:#f5efe3;--card:#fffcf5;--ink:#2a241c;--sub:#6b604f;--line:#e2d8c5;--soft:#efe7d6;--hl:#f3e3da;--bl:#8a3324;--r2:#8a3324;--ok:#8a3324;--on:#2a241c;--acc:#8a3324}
:root[data-skin=b] .bd,:root[data-skin=b] .ezl,:root[data-skin=b] .h .no,:root[data-skin=b] .h .ti,:root[data-skin=b] #pop .bd{font-family:"Noto Serif KR",serif;-webkit-font-smoothing:antialiased}
:root[data-skin=b] .bd,:root[data-skin=b] .ezl,:root[data-skin=b] #pop .bd{font-weight:500}:root[data-skin=b] .h .ti{font-weight:600}:root[data-skin=b] .h .no{font-weight:800}
:root[data-skin=b] .bd{font-size:1.03em}
:root[data-skin=b] article.a{border:1px solid var(--line)}
:root[data-skin=c]{--acc:#3b74e0}
.skh{padding-top:6px}.skt{margin:0 0 8px;font-size:13px;font-weight:700;color:var(--sub)}
.skp{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.skp button{display:flex;flex-direction:column;align-items:center;gap:6px;padding:8px 6px 8px;min-height:44px;border-radius:14px!important;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--ink)!important;cursor:pointer}
.skp button[aria-pressed=true]{border-color:var(--acc)!important;box-shadow:inset 0 0 0 1px var(--acc)}
.skp small{font-size:13px;font-weight:700}
.skv{width:100%;height:46px;border-radius:9px;display:flex;flex-direction:column;justify-content:center;gap:4px;padding:0 10px;box-sizing:border-box}
.skv b{font-size:15px;line-height:1;text-align:left}.skv i{display:block;height:4px;border-radius:2px;width:70%}.skv i+b+i{width:45%}
.sk-a .skv{background:#f2f4f6;color:#191f28}.sk-a .skv i{background:#3182f6}
.sk-b .skv{background:#f5efe3;color:#2a241c;font-family:"Noto Serif KR",serif}.sk-b .skv i{background:#8a3324}
.sk-c .skv{background:#16181d;color:#e9ebee}.sk-c .skv i{background:#5b95ff}
"""+s[j:]
    return s
