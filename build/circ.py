# 마인드맵 조 옆 항·호 숨김 / 두문자 동그라미 펜(c) / 초기화 확인 팝업
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("${d?'':cnt(a)}</span>","</span>")
    r("d?(d=='o'?'맞음':'틀림'):cnt(a)}</span>","d?(d=='o'?'맞음':'틀림'):''}</span>")
    # 동그라미: 플래그 4, 글자마다 따로
    r("f[c]|=t=='u'?1:2;","f[c]|=t=='u'?1:t=='c'?4:2;")
    r("while(e<n&&K[e]==K[p]&&f[e]==f[p])e++;","if(!(f[p]&4))while(e<n&&K[e]==K[p]&&f[e]==f[p])e++;")
    r("if(f[p]&2)c.push('mh');","if(f[p]&2)c.push('mh');if(f[p]&4&&!/\\s/.test(x[p]))c.push('mc');")
    r("PD={el,o,c:o}","PD={el,o,c:o,x:e.clientX,y:e.clientY}")
    r("const{el,o,c}=PD;","const{el,o,c,x:px,y:py}=PD;")
    r("if(s==e){const m=L.find(","if(s==e&&T=='c'){let q=s;const hit=k=>{if(k<0||k>=x.length)return false;const g=pRange(el,k,k+1);if(!g)return false;for(const b of g.getClientRects())if(px>=b.left-1&&px<=b.right+1&&py>=b.top-1&&py<=b.bottom+1)return true;return false};if(!hit(q))q=hit(q-1)?q-1:(q>=x.length?q-1:q);if(q<0||/\\s/.test(x[q]))return;const m=L.find(([a,b,t])=>t=='c'&&a<=q&&q<b);if(m){L.splice(L.indexOf(m),1);if(m[0]<q)L.push([m[0],q,'c']);if(q+1<m[1])L.push([q+1,m[1],'c'])}else L.push([q,q+1,'c'])}else if(s==e){const m=L.find(")
    r('<button class="pcl" data-pundo=','<button class="pnb" data-pen="c" aria-pressed="${PEN==\'c\'}" aria-label="동그라미 치기" title="동그라미"><span class="pci">가</span></button><button class="pcl" data-pundo=')
    r("${PEN=='u'?'밑줄':'형광펜'} 켜짐. 글자를 문질러 칠하고, 칠한 곳을 다시 문지르거나 누르면 지워져요.","${PEN=='c'?'동그라미 켜짐. 글자를 누르면 동그라미가 쳐지고, 다시 누르면 지워져요. 문지르면 여러 글자에 한 번에 쳐져요.':(PEN=='u'?'밑줄':'형광펜')+' 켜짐. 글자를 문질러 칠하고, 칠한 곳을 다시 문지르거나 누르면 지워져요.'}")
    # 초기화 확인
    r("pPush(+d.pclr);delete S.hl[d.pclr];save();one(+d.pclr)","cfm('초기화하시겠습니까?','이 조문에 칠한 밑줄, 형광펜, 동그라미가 모두 지워져요.',()=>{pPush(+d.pclr);delete S.hl[d.pclr];save();one(+d.pclr)},t)")
    r("function more(){","""function cfm(q,sub,ok,from){let w=document.getElementById('cfm');if(!w){w=document.createElement('div');w.id='cfm';document.body.appendChild(w)}
w.innerHTML=`<div class="cfb" role="dialog" aria-modal="true" aria-labelledby="cfq"><p id="cfq">${E(q)}</p>${sub?`<small>${E(sub)}</small>`:''}<div><button data-cf="0">취소</button><button data-cf="1">확인</button></div></div>`;w.hidden=false;
const close=v=>{w.hidden=true;w.innerHTML='';document.removeEventListener('keydown',kd,true);if(v)ok();else if(from&&from.focus&&document.contains(from))from.focus()},kd=e=>{if(e.key=='Escape'){e.preventDefault();close(0)}else if(e.key=='Tab'){const b=[...w.querySelectorAll('button')],i=b.indexOf(document.activeElement);e.preventDefault();b[(i+(e.shiftKey?b.length-1:1))%b.length].focus()}};
w.onclick=e=>{const b=e.target.closest('[data-cf]');if(b)close(b.dataset.cf=='1');else if(e.target==w)close(0)};document.addEventListener('keydown',kd,true);w.querySelector('[data-cf="0"]').focus()}
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.mc{display:inline-block;border:1.8px solid light-dark(#15803d,#5ee08a);border-radius:50%;padding:0 .12em;margin:0 .04em;line-height:1.25;text-indent:0}
.pci{display:inline-grid;place-items:center;width:24px;height:24px;border:2px solid currentColor;border-radius:50%;font-size:13px;font-weight:700;line-height:1}
#cfm{position:fixed;inset:0;z-index:200;background:#0008;display:grid;place-items:center;padding:20px}#cfm[hidden]{display:none}
.cfb{background:var(--card);color:var(--ink);border-radius:18px;padding:22px 20px 16px;width:min(320px,100%);box-shadow:0 10px 40px #0005}
.cfb p{font-size:17px;font-weight:700;margin:0 0 6px}.cfb small{display:block;font-size:14px;color:var(--sub);line-height:1.5}
.cfb div{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:18px}.cfb button{min-height:46px;border-radius:12px!important;font-size:16px;font-weight:700;border:0!important}
.cfb [data-cf="0"]{background:var(--soft)!important;color:var(--ink)!important}.cfb [data-cf="1"]{background:var(--ink)!important;color:var(--card)!important}
"""+s[j:]
    return s
