# 요약본 카드, 조문에서 중요도 직접 표시 -> 마인드맵 색, 빈칸 순위 필터
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    r("['o','조문','학습'","['s','요약본','이해',HE?'쉬운 말로 정리한 요약을 먼저 읽어요':'이 법은 요약본을 준비하고 있어요','<path d=\"M6 3h9l3 3v15H6zM9 10h6M9 14h6M9 18h3\"/>'],['o','조문','학습'")
    r('`<button class="pc" data-pm="${k}">','`<button class="pc" data-pm="${k}" ${k==\'s\'&&!HE?\'disabled\':\'\'}>')
    r('<div class="bd">${h}<details class="rel set"','<div class="bd">${h}${a.t==\'(삭제)\'?\'\':`<div class="rkr" role="group" aria-label="중요도"><span>중요도</span>${[1,2,3,0].map(r=>`<button class="c${r}" data-r="${a.i}-${r}" aria-pressed="${rk(a)==r}">${r?r+\'순위\':\'없음\'}</button>`).join(\'\')}</div>`}<details class="rel set"')
    r("LN+(S.mode=='b'?' 빈칸':' 조문')","LN+(S.mode=='b'?' 빈칸':S.mode=='s'?' 요약본':' 조문')")
    r("(S.mode=='b'?'조문을 펼쳐 파란 칸을 떠올린 뒤 눌러서 확인하세요.':'조문을 누르면 펼쳐져요.')","(S.mode=='b'?'조문을 펼쳐 파란 칸을 떠올린 뒤 눌러서 확인하세요.':S.mode=='s'?'쉬운 말로 정리한 요약이에요. 검수 전이라 정확한 내용은 원문으로 확인하세요.':'조문을 누르면 펼쳐져요. 펼친 조문에서 중요도를 표시하면 마인드맵과 빈칸에도 반영돼요.')")
    r("#lg,#hd,#hint","#hd,#hint")
    r("#v-list .act .p,#v-list details.set,#chips{display:none!important}","#v-list .act .p,#v-list details.set{display:none!important}")
    r("#v-list .tool{display:none!important}","#seg{display:none!important}")
    j=s.rindex('</style>');s=s[:j]+'''
.rkr{display:flex;align-items:center;flex-wrap:wrap;gap:6px;margin:16px 0 2px;padding-top:14px;border-top:1px solid var(--line)}.rkr span{font-size:14px;font-weight:600;color:var(--sub);margin-right:4px}
.rkr button{min-height:40px;padding:0 14px;border-radius:10px!important;background:var(--soft)!important;color:var(--ink)!important;border:0!important;font-weight:600;font-size:15px}
.rkr [aria-pressed=true]{background:var(--c,var(--ink))!important;color:var(--card)!important}.rkr .c0[aria-pressed=true]{background:var(--ink)!important}
.pc[disabled]{opacity:.5}.pc[disabled]::after{content:none}#v-list .tool .w{padding-top:6px}
'''+s[j:]
    return s
