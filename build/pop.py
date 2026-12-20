# 마인드맵 + 버튼: 그 자리 펼치기 대신 팝업
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    r('if(d.xp){const i=+d.xp,x=$(\'hs\').scrollLeft;EXP.has(i)?EXP.delete(i):EXP.add(i);horiz();$(\'hs\').scrollLeft=x;document.querySelector(`[data-xp="${i}"]`)?.focus({preventScroll:true});return}',
      "if(d.xp){pop(+d.xp);return}\nif('pc'in d){popx();return}\nif(d.pv){const l=DP().filter(a=>a.t!='(삭제)'),p=l.findIndex(a=>a.i==POPI),n=l[p+ +d.pv];if(n)pop(n.i);return}")
    r("const SEL='[data-xp],","const SEL='[data-pc],[data-pv],[data-xp],")
    r("aria-label=\"${lab(a)} ${o?'접기':'펼치기'}\">${o?'−':'+'}</button>","aria-label=\"${lab(a)} 조문 보기\" aria-haspopup=\"dialog\">+</button>")
    r('<button class="zr" id="zr" hidden>원래 크기로</button>','<button class="zr" id="zr" hidden>원래 크기로</button><div id="pop" hidden><div class="pbg" data-pc="1"></div><div class="pcd" role="dialog" aria-modal="true" aria-labelledby="ptt"><div class="phd"><h2 id="ptt"></h2><button class="px" data-pc="1" aria-label="닫기">✕</button></div><div class="pbd" id="pbd"></div><div class="pnv"><button data-pv="-1" id="pv0">‹ 이전 조문</button><button data-pv="1" id="pv1">다음 조문 ›</button></div></div></div>')
    i=s.index('function lhead(){')
    s=s[:i]+r'''let POPI=0,POPF=null;
function pop(i){const a=A(i);if(!a)return;if($('pop').hidden)POPF=document.activeElement;POPI=a.i;const l=DP().filter(a=>a.t!='(삭제)'),p=l.findIndex(x=>x.i==a.i);
$('ptt').innerHTML=`<span>${lab(a)}</span> ${E(a.t)}`;$('pbd').innerHTML=`<p class="pmeta">${E(sec(a))}${live.some(x=>rk(x))&&rk(a)?' · '+RN[rk(a)]:''}</p>`+a.b.filter(b=>!b.f).map(b=>`<div class="l v${b.v}${b.l?'':' n'}">${b.l?`<span>${b.l}</span>`:''}<div${b.p?' class="pre"':''}>${E(b.x)}</div></div>`).join('')+(a.z||[]).map(y=>`<details class="rel"><summary>${y.k} ${lab(y)} (${E(y.t)})</summary><div>${y.b.map(b=>`<div class="l${b.l?'':' n'}">${b.l?`<span>${b.l}</span>`:''}<div${b.p?' class="pre"':''}>${E(b.x)}</div></div>`).join('')}</div></details>`).join('');
$('pv0').disabled=p<=0;$('pv1').disabled=p>=l.length-1;$('pop').hidden=false;document.documentElement.classList.add('nos');$('pbd').scrollTop=0;$('pop').querySelector('.px').focus()}
function popx(){$('pop').hidden=true;document.documentElement.classList.remove('nos');const b=document.querySelector(`[data-xp="${POPI}"]`)||POPF;b?.focus({preventScroll:true})}
document.addEventListener('keydown',e=>{if($('pop').hidden)return;if(e.key=='Escape')popx();if(e.key=='ArrowRight')$('pv1').click();if(e.key=='ArrowLeft')$('pv0').click()});
addEventListener('hashchange',()=>{if(!$('pop').hidden)popx()});
'''+s[i:]
    j=s.rindex('</style>');s=s[:j]+'''
#pop{position:fixed;inset:0;z-index:40}#pop[hidden]{display:none}.nos,.nos body{overflow:hidden}
.pbg{position:absolute;inset:0;background:#0007}
.pcd{position:absolute;left:0;right:0;bottom:0;margin:0 auto;max-width:640px;max-height:82vh;display:flex;flex-direction:column;background:var(--card);color:var(--ink);border-radius:22px 22px 0 0!important;box-shadow:0 -8px 30px #0003;padding-bottom:env(safe-area-inset-bottom,0px)}
@media(min-width:760px){.pcd{bottom:auto;top:50%;translate:0 -50%;border-radius:22px!important;max-height:80vh}}
.phd{display:flex;align-items:flex-start;gap:10px;padding:20px 16px 8px 22px}.phd h2{flex:1;margin:0;font-size:20px;line-height:1.4}.phd h2 span{color:var(--bl)}
.px{flex:none;width:44px;height:44px;border-radius:12px!important;background:var(--soft);color:var(--sub);font-size:18px;display:grid;place-items:center}
.pbd{overflow-y:auto;padding:4px 22px 14px;font-size:16px;line-height:1.7;overscroll-behavior:contain}.pmeta{margin:0 0 10px;font-size:14px;color:var(--sub)}.pbd .l{margin:6px 0}.pbd .l>span{color:var(--sub)}.pbd details{margin-top:12px}
.pnv{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:10px 16px 16px;border-top:1px solid var(--line)}.pnv button{min-height:50px;border-radius:14px!important;background:var(--soft);color:var(--ink);font-weight:600;font-size:15px}.pnv button:disabled{opacity:.35}
'''+s[j:]
    return s
