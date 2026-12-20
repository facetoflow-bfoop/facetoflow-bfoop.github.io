# 설정: 밑줄·형광펜·중요도 색 고르기 (G.col, 모든 법 공통)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r('<div class="tc li"><a class="rw ni" href="mailto:','${colset()}<div class="tc li"><a class="rw ni" href="mailto:')
    r("if('th'in d){","if(d.uc){const[k,v]=d.uc.split('-');G.col={...(G.col||{}),[k]:+v};save();ucol();more();return} if('ucr'in d){delete G.col;save();ucol();more();return} if('th'in d){")
    r("[data-rf],","[data-rf],[data-uc],[data-ucr],")
    js=r"""<script>
const UP={u:[['파랑','#1a3fcf','#8fa8ff'],['빨강','#d4202c','#ff8a8a'],['초록','#15803d','#5ee08a'],['보라','#7a28a8','#cf96f2'],['검정','#191f28','#f2f3f5']],
c:[['초록','#15803d','#5ee08a'],['빨강','#d4202c','#ff8a8a'],['파랑','#1a3fcf','#8fa8ff'],['보라','#7a28a8','#cf96f2'],['검정','#191f28','#f2f3f5']],
h:[['노랑','#fff07a','#6b5a00'],['연두','#c6f2a0','#2f5a12'],['하늘','#bfe6ff','#14456b'],['분홍','#ffd0e4','#6b1f40'],['주황','#ffd6a8','#6b3a0c']],
r:[['빨강','#d93a3a','#ff6b6b','#fff','#fff'],['주황','#f07818','#ff9a4d','#fff','#fff'],['노랑','#f5c000','#ffd43b','#191f28','#191f28'],['초록','#1f9d55','#4ade80','#fff','#191f28'],['파랑','#1b64da','#7fb3ff','#fff','#191f28'],['보라','#7a28a8','#cf96f2','#fff','#191f28'],['회색','#6b7684','#a0a5b4','#fff','#191f28']]},
UD={u:0,h:0,c:0,1:0,2:1,3:2},ucv=k=>{const c=G.col||{};return k in c?c[k]:UD[k]},ld=(a,b)=>`light-dark(${a},${b})`;
function ucol(){let e=document.getElementById('ucs');if(!e){e=document.createElement('style');e.id='ucs';document.body.appendChild(e)}
const u=UP.u[ucv('u')]||UP.u[0],h=UP.h[ucv('h')]||UP.h[0];const ci=UP.c[ucv('c')]||UP.c[0];let c=`.mc{border-color:${ld(ci[1],ci[2])}!important}.mu{text-decoration-color:${ld(u[1],u[2])}!important}.mh{background:${ld(h[1],h[2])}!important}`;
for(const n of[1,2,3]){const p=UP.r[ucv(n)]||UP.r[UD[n]];c+=`.c${n}{--c:${ld(p[1],p[2])}!important}.c${n}:not(.rfb .c${n}):not(.lg .c${n}),.lf .c${n},.tl .c${n},.rk.c${n}{color:${ld(p[3],p[4])}!important}`}e.textContent=c}
function colset(){const sw=(k,l)=>`<div class="ucr"><span>${l}</span><div class="ucs" role="group" aria-label="${l} 색">${(k=='u'?UP.u:k=='h'?UP.h:k=='c'?UP.c:UP.r).map((p,i)=>`<button data-uc="${k}-${i}" aria-pressed="${ucv(k)==i}" aria-label="${p[0]}" title="${p[0]}" style="--s:${ld(p[1],p[2])}">${k=='u'?'<u>가</u>':k=='h'?'<mark>가</mark>':k=='c'?'<b class="ucc">가</b>':''}</button>`).join('')}</div></div>`;
return `<div class="tc ucl"><p class="lb">색상</p>${sw('u','밑줄')}${sw('h','형광펜')}${sw('c','동그라미')}${sw(1,'1순위')}${sw(2,'2순위')}${sw(3,'3순위')}<button class="ucd" data-ucr="">기본 색으로</button></div>`}
ucol();
</script>"""
    js=js.replace('<script>','').replace('</script>','').replace('\nucol();\n','\n')
    r("function more(){",js.strip()+"\nfunction more(){")
    r("save();thm()};w.prepend(b)});thm();","save();thm()};w.prepend(b)});thm();ucol();")
    j=s.rindex('</style>');s=s[:j]+"""
.ucl .ucr{display:flex;align-items:center;gap:10px;padding:8px 0}.ucl .ucr>span{width:60px;flex:none;font-size:14px;font-weight:600}
.ucs{display:flex;flex-wrap:wrap;gap:8px}.ucs button{width:36px;height:36px;min-height:0;padding:0;border-radius:50%!important;border:2px solid var(--line)!important;background:var(--s)!important;color:var(--ink)!important;font-size:15px;font-weight:700;display:grid;place-items:center}
.ucs button u{text-decoration:underline 2.5px var(--s);text-underline-offset:3px}.ucs button mark{background:var(--s);color:var(--ink);padding:0 3px;border-radius:2px}
.ucs .ucc{display:inline-grid;place-items:center;width:24px;height:24px;border:2px solid var(--s);border-radius:50%;font-size:13px}.ucs button:has(u),.ucs button:has(mark),.ucs button:has(.ucc){background:var(--card)!important}
.ucs [aria-pressed=true]{border-color:var(--ink)!important;box-shadow:0 0 0 2px var(--card),0 0 0 4px var(--ink)}
.ucd{margin-top:8px;min-height:38px;padding:0 14px;border-radius:19px!important;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--ink)!important;font-size:14px;font-weight:600}
"""+s[j:]
    return s
