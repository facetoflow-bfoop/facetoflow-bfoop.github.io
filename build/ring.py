# 법전: 순서편집 글씨, 법 아이콘 대신 외운 비율 원(시계방향 채움)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("b.innerHTML=LED?'완료':SV(","b.innerHTML=LED?'완료':'<span>순서편집</span>'+SV(")
    r("`<li class=\"lr\"><button class=\"go nt\" tabindex=\"-1\">${icon(n)}","`<li class=\"lr\"><button class=\"go nt\" tabindex=\"-1\">${ring(dn,x.c)}")
    r("`<li class=\"lr\"><button class=\"go nt${dn==x.c?' all':''}\" tabindex=\"-1\">${icon(n)}","`<li class=\"lr\"><button class=\"go nt${dn==x.c?' all':''}\" tabindex=\"-1\">${ring(dn,x.c)}")
    r("let LED=false;","let LED=false;const ring=(d,c)=>{const p=c?Math.round(d*100/c):0;return `<span class=\"rg${p>=100?' full':''}\" style=\"--p:${p}\" role=\"img\" aria-label=\"${p}% 외움\"><i></i></span>`};")
    j=s.rindex('</style>');s=s[:j]+"""
#led:not(.on){display:flex;align-items:center;gap:4px;padding:0 6px 0 10px;font-size:14px;font-weight:600}
.rg{flex:none;width:40px!important;height:40px!important;border-radius:50%!important;border:2.5px solid var(--line)!important;position:relative;margin:0 14px 0 0!important;padding:0!important;background:var(--card)!important;display:block!important}
.rg i{position:absolute;inset:3px;border-radius:50%!important;background:conic-gradient(var(--bl) calc(var(--p)*1%),transparent 0)}
.rg.full{border-color:var(--bl)}
"""+s[j:]
    return s
