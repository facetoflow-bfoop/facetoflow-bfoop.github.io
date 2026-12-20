# 두문자 칸: 두문자 켜져 있으면 0자여도 접힌 채로 보이고, 기본은 접힘(펼친 것만 S.dzo에 기억)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("""n=JJ.reduce((t,j)=>t+dzj(a,j).length,0),cl=(S.dzc||{})[a.i];""","""n=JJ.reduce((t,j)=>t+dzj(a,j).length,0),cl=!(S.dzo||{})[a.i];""")
    r("""if(!o.length)return '';const cl=(S.dzc||{})[a.i];return `<details class="dzl" data-dz="${a.i}" ${cl?'':'open'}><summary>두문자 <small>${o.length}자</small></summary><p>${o.map(E).join('<i>·</i>')}</p></details>`}""","""const cl=!(S.dzo||{})[a.i];return `<details class="dzl" data-dz="${a.i}" ${cl?'':'open'}><summary>두문자 <small>${o.length}자</small></summary><p>${o.length?o.map(E).join('<i>·</i>'):'<span class="dz0">동그라미 펜으로 글자를 찍으면 여기 모여요</span>'}</p></details>`}""")
    r("""S.dzc=S.dzc||{};if(d.open)delete S.dzc[d.dataset.dz];else S.dzc[d.dataset.dz]=1;save()""","""S.dzo=S.dzo||{};if(d.open)S.dzo[d.dataset.dz]=1;else delete S.dzo[d.dataset.dz];save()""")
    j=s.rindex('</style>');s=s[:j]+".dz0{font-size:13px;font-weight:500;color:var(--sub)}"+s[j:]
    return s
