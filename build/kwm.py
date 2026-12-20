# 조문 위 '전체 키워드' 옆에 자동/직접 고르기(S.kw, 펼친 조문의 자동/직접과 같은 값)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r('<label><input type="checkbox" id="kwo">전체 키워드</label>','<label class="tgl"><input type="checkbox" id="kwo"><span>전체 키워드</span></label>')
    r(";$('kwo').checked=S.kwo!==false;",";$('kwo').checked=S.kwo!==false;kmgU();")
    r("else if(d.km){S.kw=d.km=='1';save();list()}","else if(d.km){S.kw=d.km=='1';save();list();kmgU()}")
    r("function more(){","function kmgU(){const g=document.getElementById('kmg');if(g)g.querySelectorAll('[data-km]').forEach(b=>b.setAttribute('aria-pressed',String((b.dataset.km=='1')==!!S.kw)))}\nfunction more(){")
    j=s.rindex('</style>');s=s[:j]+"""

.opc{flex-direction:row!important;gap:8px!important;flex-wrap:wrap}
.tgl{position:relative;display:inline-flex!important;align-items:center;gap:6px;min-height:36px!important;padding:0 14px;border-radius:999px;font-size:14px;font-weight:700;cursor:pointer;background:var(--soft);color:var(--sub);border:1.5px solid var(--line)}
.tgl input{position:absolute;opacity:0;width:1px;height:1px;pointer-events:none}
.tgl span::after{content:" 숨김";font-weight:600}
.tgl:has(input:checked){background:#3182f6;color:#fff;border-color:#3182f6}
.tgl:has(input:checked) span::before{content:"✓ "}.tgl:has(input:checked) span::after{content:""}
.tgl:has(input:focus-visible){outline:2px solid #3182f6;outline-offset:2px}
"""+s[j:]
    return s
