# 설정: 색상·빈칸 답 글씨체 칸 접기(오른쪽 위 버튼, G.fold 기억)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("function more(){",r"""const FOLD={'색상':'col','빈칸 답 글씨체':'bkf'};
function foldA(){const m=document.getElementById('mr');if(!m)return;m.querySelectorAll('.tc').forEach(t=>{const lb=t.querySelector(':scope>.lb');if(!lb)return;const k=FOLD[lb.textContent.trim()];if(!k||t.querySelector(':scope>.fdb'))return;t.classList.add('fd');const cl=!!(G.fold||{})[k];t.classList.toggle('cl',cl);const b=document.createElement('button');b.className='fdb';b.dataset.fd=k;b.setAttribute('aria-expanded',String(!cl));b.setAttribute('aria-label',lb.textContent.trim()+(cl?' 펼치기':' 접기'));t.prepend(b)})}
document.addEventListener('click',e=>{const b=e.target.closest('.fdb');if(!b)return;const t=b.parentElement,cl=!t.classList.contains('cl');t.classList.toggle('cl',cl);G.fold=G.fold||{};if(cl)G.fold[b.dataset.fd]=1;else delete G.fold[b.dataset.fd];save();b.setAttribute('aria-expanded',String(!cl));b.setAttribute('aria-label',b.getAttribute('aria-label').replace(/ (접기|펼치기)$/,cl?' 펼치기':' 접기'))});
setTimeout(()=>{const m=document.getElementById('mr');if(m){new MutationObserver(foldA).observe(m,{childList:true});foldA()}},0);
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.tc.fd{position:relative}.tc.fd>.lb{padding-right:44px}
.fdb{position:absolute;top:8px;right:8px;width:40px;height:40px;border-radius:10px!important;border:0!important;background:transparent!important;color:var(--sub)!important;padding:0}
.fdb::after{content:"";position:absolute;left:50%;top:50%;width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;translate:-50% -70%;rotate:45deg;transition:rotate .15s}
.tc.cl .fdb::after{rotate:-135deg;translate:-50% -30%}
.tc.cl>*:not(.lb):not(.fdb){display:none!important}.tc.cl>.lb{margin-bottom:0!important}
"""+s[j:]
    return s
