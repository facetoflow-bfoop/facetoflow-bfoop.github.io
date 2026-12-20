# 처음 실행 안내 + 동의
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("function tuChk(){","function tuChk(){if(document.getElementById('agr'))return;")
    js=r"""function agrS(){if(localStorage.getItem('jomun-agree'))return;if(navigator.webdriver&&!localStorage.getItem('agr-test'))return;const w=document.createElement('div');w.id='agr';w.setAttribute('role','dialog');w.setAttribute('aria-modal','true');w.setAttribute('aria-labelledby','agt');
w.innerHTML=`<div class="agc"><h2 id="agt">시작하기 전에 읽어 주세요</h2><ol>
<li><b>조문 원문</b>은 법제처 국가법령정보센터 자료를 옮겨 왔어요. 매달 업데이트하지만 최근 개정이 늦게 들어올 수 있어요.</li>
<li><b>요약·키워드</b>는 공부를 돕는 용도예요. AI가 만든 요약엔 틀린 곳이 있을 수 있으니 시험 공부는 원문 기준으로 해 주세요.</li>
<li><b>시험 범위</b>는 각 시험 공고에서 꼭 확인해 주세요. 앱의 법 목록은 참고용이에요.</li>
<li>이 앱은 <b>법률 자문이 아니에요.</b> 앱 내용만 믿고 생긴 손해는 책임지기 어려워요.</li>
<li><b>공부 기록</b>(밑줄, 외운 표시 등)은 이 기기에만 저장돼요. 앱을 지우거나 폰을 바꾸면 사라지니까 설정 › 내 기록에서 가끔 내보내 두세요.</li>
<li>개인정보는 따로 모으지 않아요. <a href="https://facetoflow-bfoop.github.io/privacy.html" target="_blank" rel="noopener">개인정보처리방침</a></li>
</ol><p id="agm" class="agm" role="alert" hidden>동의해야 앱을 쓸 수 있어요.</p><div class="agb"><button id="agx">동의하지 않습니다</button><button id="agy">동의합니다</button></div></div>`;
document.body.appendChild(w);document.body.style.overflow='hidden';const b=w.querySelector('#agy');w.querySelector('#agx').onclick=()=>{w.querySelector('#agm').hidden=false};b.focus();b.onclick=()=>{localStorage.setItem('jomun-agree',new Date().toISOString().slice(0,10));w.remove();document.body.style.overflow='';try{tuChk()}catch(e){}}}
setTimeout(agrS,0);
"""
    r("function more(){",js+"function more(){")
    css="""#agr{position:fixed;inset:0;z-index:300;background:#000a;display:grid;place-items:center;padding:16px;overflow:auto}
.agc{background:var(--card);color:var(--ink);border-radius:18px;padding:22px 20px 18px;max-width:460px;width:100%;max-height:calc(100dvh - 32px);overflow:auto;box-shadow:0 10px 40px #0005}
.agc h2{margin:0 0 12px;font-size:20px}.agc ol{margin:0 0 18px;padding-left:20px;display:grid;gap:10px;font-size:15px;line-height:1.55}.agc li::marker{color:var(--sub);font-weight:700}
.agc a{color:var(--acc,#3182f6)}#agr .agb{display:flex;gap:8px}#agx{flex:1;min-height:52px;border:0;border-radius:12px;background:light-dark(#eef0f3,#2a2d34);color:var(--ink);font-size:16px;font-weight:700}.agm{margin:0 0 10px;color:light-dark(#d93a3a,#ff6b6b);font-size:14px;font-weight:600;text-align:center}#agy{flex:1;min-height:52px;border:0;border-radius:12px;background:var(--acc,#3182f6);color:#fff;font-size:16px;font-weight:700}
"""
    j=s.rindex('</style>');s=s[:j]+css+s[j:]
    return s
