# 설정: 빈칸 답 글씨체 고르기(G.bkf). 빈칸 풀린 답(.k.s)에만 적용
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("${colset()}${bakset()}${tutset()}","${colset()}${bkfset()}${bakset()}${tutset()}")
    r("function more(){",r"""const BKF=[['','본문 그대로','inherit','1em',''],['h','손글씨','var(--pen)','1.7em',''],['g','둥근 손글씨','"Gaegu",var(--pen)','1.45em','Gaegu:wght@700'],['s','고딕','inherit','1.15em',''],['m','명조','"Nanum Myeongjo",serif','1.15em','Nanum+Myeongjo:wght@700']];
const BKC=[['','var(--r2)'],['r','light-dark(#d92d20,#ff8a80)'],['g','light-dark(#15803d,#5ee08a)'],['p','light-dark(#7a28a8,#cf96f2)'],['k','var(--ink)']];
function bkfA(){const c=BKC.find(x=>x[0]==(G.bkc||''))||BKC[0];document.documentElement.style.setProperty('--bkc',c[1]);const f=BKF.find(x=>x[0]==(G.bkf||''))||BKF[0],d=document.documentElement.style;d.setProperty('--bkf',f[2]);d.setProperty('--bks',f[3]);d.setProperty('--bkw',f[0]?'400':'inherit');d.setProperty('--bkl',f[0]?'.9':'inherit');for(const x of BKF)if(x[4]&&(x[0]==f[0]||$('mr')&&!$('v-more').hidden)&&!document.getElementById('bkf-'+x[0])){const l=document.createElement('link');l.id='bkf-'+x[0];l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family='+x[4]+'&display=swap';document.head.append(l)}}
function bkfset(){bkfA();return `<div class="tc"><p class="lb">빈칸 답 글씨체</p><div class="bkfs">${BKF.map(([k,n,ff,fs])=>`<button data-bkf="${k}" aria-pressed="${(G.bkf||'')==k}"><span style="font-family:${ff.replace(/"/g,"'")};font-size:${fs}">감정평가</span><small>${n}</small></button>`).join('')}</div><p class="sm bkcl">글씨 색</p><div class="bkcs">${BKC.map(([k,c])=>`<button data-bkc="${k}" aria-pressed="${(G.bkc||'')==k}" aria-label="${['기본 파랑','빨강','초록','보라','검정'][BKC.findIndex(x=>x[0]==k)]}" style="--c:${c}"></button>`).join('')}</div></div>`}
document.addEventListener('click',e=>{const b=e.target.closest('[data-bkf]');if(!b)return;G.bkf=b.dataset.bkf;save();bkfA();b.parentElement.querySelectorAll('[data-bkf]').forEach(x=>x.setAttribute('aria-pressed',String(x==b)))});
document.addEventListener('click',e=>{const b=e.target.closest('[data-bkc]');if(!b)return;G.bkc=b.dataset.bkc;save();bkfA();b.parentElement.querySelectorAll('[data-bkc]').forEach(x=>x.setAttribute('aria-pressed',String(x==b)))});
setTimeout(bkfA,0);
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.k.s{font-family:var(--bkf,inherit)!important;font-size:var(--bks,1em)!important;font-weight:var(--bkw,inherit)!important;line-height:var(--bkl,inherit)!important;color:var(--bkc,var(--r2))!important;border-bottom-color:var(--bkc,var(--r2))!important}
.bkfs button span{color:var(--bkc,var(--r2))!important}
.bkcl{margin:14px 0 8px!important;font-weight:700;color:var(--sub)}.bkcs{display:flex;gap:10px}.bkcs button{width:36px;height:36px;border-radius:50%!important;background:var(--c)!important;border:0!important;padding:0}.bkcs button[aria-pressed=true]{box-shadow:0 0 0 3px var(--card),0 0 0 5px var(--ink)}
.bkfs{display:grid;grid-template-columns:1fr 1fr;gap:8px}.bkfs button:first-child{grid-column:1/-1}
.bkfs button{min-height:68px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;border-radius:12px!important;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--ink)!important}
.bkfs button span{color:var(--r2);font-weight:700;line-height:1.1}.bkfs button small{font-size:12px;color:var(--sub);font-weight:600}
.bkfs button[aria-pressed=true]{border-color:#3182f6!important;box-shadow:inset 0 0 0 1px #3182f6}
"""+s[j:]
    return s
