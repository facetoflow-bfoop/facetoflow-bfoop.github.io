# 설정 맨 위 "학습 순서"(사용자 가이드): 단계 누르면 그 탭으로
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("""$('mr').innerHTML=`<div class="tc li"><button class="rw ni" data-go="exam">""","""$('mr').innerHTML=`${gdset()}<div class="tc li"><button class="rw ni" data-go="exam">""")
    r("function more(){",r"""FOLD['학습 순서']='gd';
const GD=[['이해','처음 법전을 접한다면',[['laws','법전','순서편집으로 필요한 법만 순서대로 놓기'],['jo','조문','요약본 훑어보며 전체 흐름 이해하기']]],
['세팅','이미 공부 중이라면 여기부터',[['mm','마인드맵','조문마다 중요도(1·2·3순위) 표시하기'],['jo','조문','중요한 부분은 밑줄, 키워드는 형광펜 칠하기','빈칸 탭에서 직접을 누르면 형광펜 친 부분이 빈칸이 돼요']]],
['암기','',[['mm','마인드맵','구조를 보며 조문 번호와 제목 외우기'],['jo','조문','키워드 외우기, 동그라미 펜으로 두문자 표시'],['bk','빈칸','자동이나 직접으로 키워드 테스트'],['bk','빈칸','전체를 눌러 번호만 남기고 다 가린 뒤 테스트'],['bk','빈칸','외웠으면 외웠어요 체크','법전 진행도 원이 채워져요']]]];
function gdset(){return `<div class="tc gd"><p class="lb">학습 순서</p><p class="sm">처음이면 1단계부터, 이미 공부 중이면 2단계부터 시작하세요. 누르면 그 화면으로 가요.</p>${GD.map(([t,w,a],n)=>`<div class="gds"><p class="gdh"><b>${n+1}</b>${t}${w?`<small>${w}</small>`:''}</p><ol>${a.map(([k,tb,x,h])=>`<li><button data-gd="${k}"><span class="gdt">${tb}</span><span class="gdx">${x}${h?`<small>${h}</small>`:''}</span></button></li>`).join('')}</ol></div>`).join('')}</div>`}
document.addEventListener('click',e=>{const b=e.target.closest('[data-gd]');if(!b)return;const t=document.querySelector(`#tabs [data-tab="${b.dataset.gd}"]`);(t&&!t.classList.contains('off')?t:document.querySelector('#tabs [data-tab="laws"]')).click()});
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.gd .gds{margin-top:12px}.gdh{display:flex;align-items:center;gap:8px;font-weight:800;font-size:15px;margin:0 0 6px}
.gdh b{display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#3182f6;color:#fff;font-size:12px}
.gdh small{font-weight:600;font-size:12px;color:var(--sub)}
.gd ol{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.gd ol button{width:100%;display:flex;align-items:flex-start;gap:10px;text-align:left;min-height:44px;padding:10px 12px;border-radius:12px!important;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--ink)!important;font-size:14px;font-weight:600}
.gdt{flex:none;min-width:56px;font-size:12px;font-weight:800;color:#3182f6;padding-top:2px}
.gdx{flex:1;line-height:1.45}.gdx small{display:block;font-size:12px;color:var(--sub);font-weight:500;margin-top:2px}
.gd ol button::after{content:"›";color:var(--sub);font-size:18px;line-height:1}
"""+s[j:]
    return s
