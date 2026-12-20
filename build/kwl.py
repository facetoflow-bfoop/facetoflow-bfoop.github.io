# 조문 목록: 두문자 표시 체크 없앰, 키워드 표시 → 전체 키워드
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r('<label><input type="checkbox" id="kw">키워드 표시</label><label><input type="checkbox" id="mm">두문자 표시</label>','<label><input type="checkbox" id="kw">전체 키워드</label>')
    r(";$('kw').checked=S.kw;$('mm').checked=S.mm}",";$('kw').checked=S.kw}")
    return s
