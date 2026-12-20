# 빈칸 '전체': 줄마다 번호(1. ①)만 남기고 글 전체를 빈칸으로(S.bk='f')
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("ks=(a,j)=>S.bk=='d'?","ks=(a,j)=>S.bk=='f'?(()=>{const x=a.b[j].x||'';let s=0,e=x.length;while(s<e&&/\\s/.test(x[s]))s++;while(e>s&&/\\s/.test(x[e-1]))e--;return e>s?[[s,e]]:[]})():S.bk=='d'?")
    r("""<button data-bk="a" aria-pressed="${S.bk!='d'}">자동</button>""","""<button data-bk="a" aria-pressed="${S.bk!='d'&&S.bk!='f'}">자동</button>""")
    r("""<button data-bk="d" aria-pressed="${S.bk=='d'}">직접</button></div>""","""<button data-bk="d" aria-pressed="${S.bk=='d'}">직접</button><button data-bk="f" aria-pressed="${S.bk=='f'}">전체</button></div>""")
    return s
