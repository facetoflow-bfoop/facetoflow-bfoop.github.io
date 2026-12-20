# 마인드맵 전체 가리기/보이기: 가리면 제목·순위색 숨김, 누르면 그 조문만 드러남
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("const hid=!z&&HD&&!peek.has(a.i),c=`c${r}","const hid=HD&&!peek.has(a.i),c=hid?'c0 hdn':`c${r}")
    r("""const hid=HD&&!peek.has(a.i),d=S.done[a.i];return `<button class="c${r}${MF!==''&&r!=MF?' dim':''}\"""","""const hid=HD&&!peek.has(a.i),d=S.done[a.i];return `<button class="${hid?'c0 hdn':`c${r}${MF!==''&&r!=MF?' dim':''}`}\"""")
    r("if(d.n){pop(+d.n);return}","if(d.n){const i=+d.n;if(HD&&!peek.has(i)){peek.add(i);t.outerHTML=leaf(A(i))}pop(i);return}")
    r('<button class="zf" id="zf" data-zf=""></button>','<button class="zf" id="mhd" data-mhd=""></button><button class="zf" id="zf" data-zf=""></button>')
    r("[data-rf],[data-rkx],[data-zf],","[data-rf],[data-rkx],[data-zf],[data-mhd],")
    r("if('zf'in d){zfit();return}","if('zf'in d){zfit();return} if('mhd'in d){HD=!HD;peek.clear();map();return}")
    r("function zlb(){","function zlb(){const m=$('mhd');if(m){m.textContent=HD?'전체 보이기':'전체 가리기';m.setAttribute('aria-pressed',HD)}")
    j=s.rindex('</style>');s=s[:j]+"#mhd{margin-left:auto}@media(max-width:699px){#rfM{flex-wrap:wrap}#rfM>div{flex:1 1 100%}}"+s[j:]
    return s
