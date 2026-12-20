# 법전 한 줄에 법·령·칙, 아이콘 회색, 중요도 빨주노
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    s=s.replace("IDX.map(x=>x.n)","IDX.filter(x=>!x.up).map(x=>x.n)")
    r("x?[...new Set(EX[x].flatMap(g=>g[1]))].length:IDX.length","x?[...new Set(EX[x].flatMap(g=>g[1]))].length:IDX.filter(x=>!x.up).length")
    a='`<li><button class="go${dn==x.c?\' all\':\'\'}" data-law="${E(n)}">${icon(n)}'
    r(a,"IDX.some(y=>y.up==n)?`<li class=\"lr\"><button class=\"go nt\" tabindex=\"-1\">${icon(n)}<b>${E(al(n))}<small>${x.c}개 조문${dn?' · '+(dn==x.c?'다 외움':dn+'개 외움'):''}</small></b></button><span class=\"lp\">${[['법',n,'p0'],...IDX.filter(y=>y.up==n).sort((a,b)=>a.ty<b.ty?-1:1).map(y=>[y.ty,y.n,y.ty=='령'?'p1':'p2'])].map(([t,m,c])=>`<button class=\"pl ${c}\" data-law=\"${E(m)}\" aria-label=\"${E(al(m))} 열기\">${t}</button>`).join('')}</span></li>`:"+a)
    r('`<li><button class="go${dn==x.c?\' all\':\'\'}" data-law="${E(n)}">${icon(n)}','`<li class="lr"><button class="go nt${dn==x.c?\' all\':\'\'}" tabindex="-1">${icon(n)}')
    r("`<span>${x.c}개 조문</span>`}</button></li>`};","`<span>${x.c}개 조문</span>`}</button><span class=\"lp\"><button class=\"pl p0\" data-law=\"${E(n)}\" aria-label=\"${E(al(n))} 열기\"><svg width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M5 12h14M13 6l6 6-6 6\"/></svg></button></span></li>`};")
    r("${icon(n)}<b>${E(al(n))}${al(n)!=n?`<small>${E(n)}</small>`:''}</b>${dn?`<span class=\"pg\">${dn==x.c?'다 외움!':dn+' / '+x.c}</span>`:`<span>${x.c}개 조문</span>`}</button><span class=\"lp\">","${icon(n)}<b>${E(al(n))}<small>${x.c}개 조문${dn?' · '+(dn==x.c?'다 외움':dn+'개 외움'):''}</small></b></button><span class=\"lp\">")
    r("$('pks').textContent=`","$('pks').textContent=(IDX.find(x=>x.n==LF)?.up?(IDX.find(x=>x.n==LF).ty=='령'?'시행령':'시행규칙')+' · ':'')+`")
    j=s.rindex('</style>');s=s[:j]+'''
#laws .ic,#lhd .ic{--c:#8b95a1!important}
.pick li.lr{display:flex;align-items:center;padding-right:14px;background:var(--card)}.pick li.lr .go{flex:1;min-width:0;padding-right:8px!important}.pick li.lr .go::after{content:none!important}
.pick .go.nt{pointer-events:none;cursor:default}.pick li.lr .go b{margin-right:0!important}
.lp{display:flex;gap:6px;flex:none}.pick .pl{width:50px!important;min-height:40px!important;padding:0!important;justify-content:center!important;border-radius:11px!important;font-size:15px!important;font-weight:700!important;color:var(--pc)!important;background:color-mix(in srgb,var(--pc) 14%,transparent)!important}.pick .pl::after{content:none!important}
.p0{--pc:light-dark(#7c5cff,#a594ff)}.p1{--pc:light-dark(#0b8fcf,#4cc3ff)}.p2{--pc:light-dark(#15923f,#4ade80)}
.c1{--c:light-dark(#d93a3a,#ff6b6b)!important}.c2{--c:light-dark(#f07818,#ff9a4d)!important}.c3{--c:light-dark(#f5c000,#ffd43b)!important}
.lf .c1,.lf .c2,.tl .c1,.tl .c2,.rk.c1,.rk.c2{background:var(--c)!important;border-color:var(--c)!important;color:#fff!important}
.lf .c3,.tl .c3,.rk.c3{background:var(--c)!important;border-color:var(--c)!important;color:#191f28!important}
.lg button{color:var(--ink)!important;box-shadow:inset 0 -4px 0 var(--c,var(--line))!important}.rkr .c3[aria-pressed=true]{color:#191f28!important}.rkr .c1[aria-pressed=true],.rkr .c2[aria-pressed=true]{color:#fff!important}
'''+s[j:]
    return s
