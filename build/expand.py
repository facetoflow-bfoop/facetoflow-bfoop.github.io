# 마인드맵에서 조문 옆 버튼으로 그 자리에서 펼치기
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    r("function leaf(a){","const EXP=new Set;\nfunction leaf(a){const h=leaf0(a);if(a.t=='(삭제)')return h;const o=EXP.has(a.i);return `<div class=\"lw\">${h}<button class=\"xb\" data-xp=\"${a.i}\" aria-expanded=\"${o}\" aria-label=\"${lab(a)} ${o?'접기':'펼치기'}\">${o?'−':'+'}</button></div>${o?`<div class=\"xp\"><p class=\"xt\"><b>${lab(a)}</b> ${E(a.t)}</p>${a.b.filter(b=>!b.f).map(b=>`<div class=\"l v${b.v}${b.l?'':' n'}\">${b.l?`<span>${b.l}</span>`:''}<div${b.p?' class=\"pre\"':''}>${E(b.x)}</div></div>`).join('')}</div>`:''}`}\nfunction leaf0(a){")
    r("if(d.tab){","if(d.xp){const i=+d.xp,x=$('hs').scrollLeft;EXP.has(i)?EXP.delete(i):EXP.add(i);horiz();$('hs').scrollLeft=x;document.querySelector(`[data-xp=\"${i}\"]`)?.focus({preventScroll:true});return}\nif(d.tab){")
    r("const SEL='[data-pm],","const SEL='[data-xp],[data-pm],")
    r("SEL2=0;peek=new Set;shut=new Set;IX='';","SEL2=0;peek=new Set;shut=new Set;IX='';EXP.clear();")
    j=s.rindex('</style>');s=s[:j]+'''
.lw{display:flex;align-items:stretch;gap:3px}.lw>button:first-child{flex:1;min-width:0}
.lf .xb{flex:none;width:26px;min-height:44px;padding:0!important;border:1px solid var(--line)!important;background:var(--card)!important;color:var(--sub)!important;font-size:18px!important;font-weight:600!important;text-align:center;display:grid;place-items:center}.lf .xb::before{content:none!important}.lf .xb[aria-expanded=true]{color:var(--bl)!important;border-color:var(--bl)!important}
.xp{width:min(300px,78vw);box-sizing:border-box;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:2px 0 6px;font-size:15px;line-height:1.6;color:var(--ink);text-align:left;white-space:normal}
.cols>div:has(.xp){min-width:max-content!important}.hz:has(.xp){width:max-content}.hz:has(.xp) .cols>div:not(:has(.xp)){min-width:max-content}.xp .xt{margin:0 0 6px;font-weight:600}.xp .l{font-size:15px;margin:4px 0}.xp .l>span{color:var(--sub)}
'''+s[j:]
    return s
