# 시험 고르기 화면 아이콘 없앰
def run(s):
    a='<span class="ic" style="--c:${c[0]}" aria-hidden="true">${SV(c[1])}</span><b>${x||\'모든 법 보기\'}</b>'
    assert s.count(a)==1;s=s.replace(a,'<b>${x||\'모든 법 보기\'}</b>')
    j=s.rindex('</style>');s=s[:j]+"\n#exams .go{grid-template-columns:1fr auto!important}#exams .go .ic{display:none}\n#v-laws .pick li.ed .hb.sh{display:inline-flex!important;align-items:center}\n"+s[j:]
    return s
