# 처음 쓰는 사람용 화면별 사용법 안내(코치마크). G.tut에 본 안내 저장, 설정에서 다시 보기
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("${colset()}${bakset()}","${colset()}${bakset()}${tutset()}")
    r("function more(){",r"""function tutset(){return `<div class="tc"><p class="lb">사용법</p><button class="tub" data-tur="">사용법 안내 다시 보기</button><p class="sm" id="tum" role="status"></p></div>`}
const TU={
laws:[['#laws li .pl.p1','법 들어가기','법·령·칙 버튼을 눌러 그 법을 공부해요. 왼쪽 원은 외운 비율이에요.',e=>e.parentElement],
 ['#led','순서편집','법 순서를 바꾸거나, 안 보는 법을 숨길 수 있어요.'],
 ['#tabs','아래 메뉴','법을 고른 뒤 마인드맵·조문·빈칸을 오가요. 설정에서 색상과 기록 백업을 할 수 있어요.']],
pick:[['#v-pick .pc','공부 방법 고르기','요약본, 조문, 마인드맵, 빈칸 중에 골라 시작해요. 아래 메뉴로 언제든 바꿀 수 있어요.',e=>e.parentElement]],
map:[['#v-map [data-vw]','보기 방식','조 번호만 볼지, 제목까지 볼지 골라요.',e=>e.parentElement],
 ['#v-map [data-rf]','순위 골라 보기','중요도를 매긴 조만 골라 볼 수 있어요. 초기화는 이 법의 중요도를 모두 지워요.',e=>e.parentElement],
 ['#zf','화면맞춤','구조도 전체를 한 화면에 맞춰요. 다시 누르면 원래 크기로 돌아가요.'],
 ['#v-map [data-n]','조 누르기','조를 누르면 본문을 보고 중요도를 바로 정할 수 있어요. 화면은 끌어서 움직여요.']],
jo:[['#q','검색','조 번호나 낱말로 조문을 찾아요.'],
 ['.opc','한 번에 숨기기','전체 키워드를 끄면 키워드·밑줄·형광펜이, 전체 두문자를 끄면 동그라미가 숨겨져요.'],
 ['#v-list [data-rf]','순위 골라 보기','중요도를 매긴 조만 골라 볼 수 있어요.',e=>e.parentElement],
 ['#list [data-o]','조 펼치기','조 제목을 누르면 본문이 펼쳐져요. 펼친 조문에서 중요도와 펜을 쓸 수 있어요.']],
art:[['#list .rkt','중요도','이 조의 중요도를 1~3순위로 정해요. 마인드맵 색에도 바로 반영돼요.'],
 ['#prl','오른쪽 펜 막대','지금 테두리 친 조문에 적용돼요. 위부터 키워드 자동·직접, 밑줄, 형광펜, 동그라미(두문자), 되돌리기, 초기화예요. 펜을 고르고 글자를 문지르면 칠해지고, 다시 문지르면 지워져요.']],
bk:[['#prl','오른쪽 막대','자동은 키워드, 직접은 내가 형광펜 칠한 곳, 전체는 번호만 남기고 글 전체가 빈칸이 돼요. 맨 아래 외움을 누르면 법전 진행도에 반영돼요.'],
 ['#list [data-o]','빈칸 풀기','조를 펼치고 빈칸을 누르면 답이 보여요.']]};
let TUO=null;
function tuVis(e){if(!e)return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!='hidden'&&!e.closest('[hidden]')}
function tuKey(){const v=[...document.querySelectorAll('main>section,section[id^=v-]')].find(x=>!x.hidden&&x.id&&x.id.startsWith('v-'));if(!v)return null;const id=v.id.slice(2);
 if(id=='laws')return document.querySelector('#laws li .pl.p1')?'laws':null;if(id=='pick'||id=='map')return id;
 if(id=='list'){if(S.mode=='b')return 'bk';const o=[...document.querySelectorAll('#list .rkt')].some(tuVis);return o?'art':'jo'}return null}
function tuChk(){if(TUO||!$('pop').hidden||($('cfm')&&!$('cfm').hidden))return;if(navigator.webdriver&&!localStorage.getItem('tut-test'))return;G.tut=G.tut||{};if(G.tut.off)return;const k=tuKey();if(!k||G.tut[k])return;
 const st=TU[k].map(([q,t,d,f])=>{const e=[...document.querySelectorAll(q)].find(tuVis);return e?{e:f?f(e):e,t,d}:null}).filter(Boolean);if(!st.length)return;tuOpen(k,st)}
function tuOpen(k,st){const o=document.createElement('div');o.className='tuo';o.innerHTML='<i class="tum"></i><i class="tum"></i><i class="tum"></i><i class="tum"></i><div class="tuh"></div><div class="tub2" role="dialog" aria-modal="true" aria-labelledby="tut"><p class="tun"></p><h2 id="tut"></h2><p class="tud"></p><div class="tuf"><button class="tus">건너뛰기</button><button class="tux">다음</button></div></div>';document.body.append(o);TUO={k,st,i:0,o};
 o.querySelector('.tus').onclick=()=>{G.tut=G.tut||{};G.tut.off=1;tuEnd()};o.querySelector('.tux').onclick=()=>{TUO.i++;TUO.i<TUO.st.length?tuShow():tuEnd()};o.addEventListener('click',e=>e.stopPropagation());tuShow()}
function tuShow(){const{st,i,o}=TUO,s=st[i],e=s.e;const fx=getComputedStyle(e).position=='fixed'||e.closest('#tabs');if(!fx)e.scrollIntoView({block:'center'});
 o.querySelector('.tun').textContent=`${i+1} / ${st.length}`;o.querySelector('#tut').textContent=s.t;o.querySelector('.tud').textContent=s.d;o.querySelector('.tux').textContent=i==st.length-1?'알겠어요':'다음';
 o.querySelector('.tus').hidden=i==st.length-1;setTimeout(tuPos,fx?0:260);o.querySelector('.tux').focus({preventScroll:true})}
function tuPos(){if(!TUO)return;const{st,i,o}=TUO,r=st[i].e.getBoundingClientRect(),p=6,h=o.querySelector('.tuh'),b=o.querySelector('.tub2'),W=innerWidth,H=innerHeight;
 const t=Math.max(4,r.top-p),l=Math.max(4,r.left-p),w=Math.min(W-8,r.width+p*2),hh=Math.min(H-8,r.bottom+p)-t;const H2=Math.max(hh,20);Object.assign(h.style,{top:t+'px',left:l+'px',width:w+'px',height:H2+'px'});const m=o.querySelectorAll('.tum'),R=(e,a,b,c,d)=>Object.assign(e.style,{top:a+'px',left:b+'px',width:Math.max(0,c)+'px',height:Math.max(0,d)+'px'});R(m[0],0,0,W,t);R(m[1],t+H2,0,W,H-t-H2);R(m[2],t,0,l,H2);R(m[3],t,l+w,W-l-w,H2);
 const bw=Math.min(340,W-24),bl=Math.min(Math.max(12,r.left+r.width/2-bw/2),W-bw-12);b.style.width=bw+'px';b.style.left=bl+'px';const bh=b.offsetHeight;
 if(t+hh+12+bh<H-8){b.style.top=(t+hh+12)+'px'}else if(t-12-bh>8){b.style.top=(t-12-bh)+'px'}else{b.style.top=Math.max(8,(H-bh)/2)+'px'}}
function tuEnd(){if(!TUO)return;G.tut=G.tut||{};G.tut[TUO.k]=1;TUO.o.remove();TUO=null;save()}
addEventListener('resize',tuPos);addEventListener('scroll',()=>{if(TUO)tuPos()},true);
setInterval(tuChk,700);
document.addEventListener('click',e=>{if(e.target.closest('[data-tur]')){G.tut={};save();const m=$('tum');if(m)m.textContent='각 화면에 처음 들어갈 때 안내가 다시 나와요.'}});
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.tuo{position:fixed;inset:0;z-index:9999}.tum{position:fixed;background:rgba(0,0,0,.6)}
.tuh{position:fixed;border-radius:14px;outline:2px solid #fff;pointer-events:none}
.tub2{position:fixed;background:var(--card,#fff);color:var(--ink,#111);border-radius:18px;padding:18px 18px 14px;box-shadow:0 10px 40px rgba(0,0,0,.35)}
.tub2 .tun{margin:0;font-size:13px;font-weight:700;color:#3182f6}.tub2 h2{margin:4px 0 6px;font-size:19px;font-weight:800}.tub2 .tud{margin:0;font-size:15.5px;line-height:1.55;word-break:keep-all}
.tuf{display:flex;justify-content:flex-end;gap:8px;margin-top:14px}.tuf button{min-height:44px;padding:0 16px;border-radius:12px;font-size:15px;font-weight:700;border:0}
.tus{background:transparent!important;color:var(--sub)!important}.tus[hidden]{display:none}.tux{background:#3182f6!important;color:#fff!important;min-width:96px}
.tub{width:100%;min-height:46px;border-radius:12px!important;font-size:15px;font-weight:700;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--ink)!important}
"""+s[j:]
    return s
