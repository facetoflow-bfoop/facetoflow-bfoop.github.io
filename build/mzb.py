# 빈칸: 조문마다 '외웠어요' 체크(S.done='o', 법전 외운 비율 원과 같은 값)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("""<button data-bk="d" aria-pressed="${S.bk=='d'}">직접</button></div>`:`<span>키워드</span>""","""<button data-bk="d" aria-pressed="${S.bk=='d'}">직접</button></div><button class="mzb" data-mz="${a.i}" aria-pressed="${S.done[a.i]=='o'}">${S.done[a.i]=='o'?'✓ 외웠어요':'외웠으면 체크'}</button>`:`<span>키워드</span>""")
    r("function more(){",r"""document.addEventListener('click',e=>{const b=e.target.closest('[data-mz]');if(!b)return;e.stopPropagation();e.preventDefault();const i=+b.dataset.mz;if(S.done[i]=='o')delete S.done[i];else S.done[i]='o';save();try{bars();tools()}catch(x){}one(i)},true);
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.mzb{margin-left:auto;min-height:40px;padding:0 16px;border-radius:999px!important;font-size:14px;font-weight:700;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--sub)!important}
.mzb[aria-pressed=true]{background:var(--ok,#16a34a)!important;border-color:var(--ok,#16a34a)!important;color:#fff!important}
"""+s[j:]
    return s
