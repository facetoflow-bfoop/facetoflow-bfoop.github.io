# 키워드 자동/직접 + 직접 밑줄·형광펜
def run(s):
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,a[:60];s=s.replace(a,b)
    # 빈칸 자동/직접: 직접이면 형광펜 칠한 곳이 빈칸
    r("const PF=['mode','kw','mm','view','full']","const PF=['mode','kw','mm','view','full','bk']")
    r("mode:'b',kw:true,mm:true}","mode:'b',kw:true,mm:true,hl:{},bk:'a'}")
    r("ks=(a,j)=>S.bl[a.i+'-'+j]??a.b[j].k;","ks0=(a,j)=>S.bl[a.i+'-'+j]??a.b[j].k,ks=(a,j)=>S.bk=='d'?(((S.hl||{})[a.i]||{})[j]||[]).filter(m=>m[2]=='h').map(m=>[m[0],m[1]]):ks0(a,j);")
    r("function txt(a,j){const b=a.b[j],k=ks(a,j),x=b.x;","function txt(a,j){const b=a.b[j],k=(edit==a.i||S.mode!='b'?ks0:ks)(a,j),x=b.x;")
    r("S.bl[i+'-'+j]=[...ks(A(i),j)","S.bl[i+'-'+j]=[...ks0(A(i),j)")
    r("S.bl[i+'-'+j]=ks(A(i),j).filter","S.bl[i+'-'+j]=ks0(A(i),j).filter")
    r("l.push('빈칸: '+a.b.flatMap((b,j)=>ks(a,j)","l.push('빈칸: '+a.b.flatMap((b,j)=>ks0(a,j)")
    r('${ed?\'\':`<div class="act" style="margin:0"><button data-edit=','${ed||S.bk==\'d\'?\'\':`<div class="act" style="margin:0"><button data-edit=')
    r('<div>${txt(a,j)}</div>','<div data-tx="${a.i}-${j}">${txt(a,j)}</div>')
    # 본문 그리기: 키워드·밑줄·형광펜 겹쳐서
    i=s.index("let h='',p=0;for(const[s,e]of k){const id=a.i+'-'+j+'-'+s");e=s.index("return b.p?",i)
    s=s[:i]+r"""const M=((S.hl||{})[a.i]||{})[j]||[],n=x.length,f=new Uint8Array(n),K=new Int32Array(n).fill(-1);for(const[s,e]of k)for(let c=s;c<e;c++)K[c]=s;for(const[s,e,t]of M)for(let c=s;c<Math.min(e,n);c++)f[c]|=t=='u'?1:2;
let h='',p=0;while(p<n){if(K[p]>=0&&S.mode=='b'){const s=K[p];let e=p;while(e<n&&K[e]==s)e++;const id=a.i+'-'+j+'-'+s,t=E(x.slice(s,e));h+=shown.has(id)?`<span class="k s" role="button" tabindex="0" data-show="${id}" aria-label="${t}, 눌러서 가리기">${t}</span>`:`<span class="k q" role="button" tabindex="0" aria-label="빈칸, 눌러서 확인" data-show="${id}">${t}</span>`;p=e;continue}
let e=p+1;while(e<n&&K[e]==K[p]&&f[e]==f[p])e++;const t=E(x.slice(p,e)),c=[];if(K[p]>=0&&S.kw)c.push('k w');if(f[p]&1)c.push('mu');if(f[p]&2)c.push('mh');h+=c.length?`<span class="${c.join(' ')}">${t}</span>`:t;p=e}"""+s[e:]
    # 도구 줄
    I='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    U=I+'<path d="M14.5 4.5l3 3L9 16l-4 1 1-4z"/><path d="M4 21h16"/></svg>'
    H=I+'<path d="M9 15l-2 2v2h4l2-2"/><path d="M9 15l7.5-7.5a2.1 2.1 0 0 1 3 3L12 18z"/><path d="M3 21h8"/></svg>'
    r("${r?r+'순위':'없음'}</button>`).join('')}</div>`}",
      "${r?r+'순위':'없음'}</button>`).join('')}${S.mode=='s'||ed?'':`<div class=\"pnt\">${S.mode=='b'?`<span>빈칸</span><div class=\"kmo\" role=\"group\" aria-label=\"빈칸 고르기\"><button data-bk=\"a\" aria-pressed=\"${S.bk!='d'}\">자동</button><button data-bk=\"d\" aria-pressed=\"${S.bk=='d'}\">직접</button></div>`:`<span>키워드</span><div class=\"kmo\" role=\"group\" aria-label=\"키워드 표시\"><button data-km=\"1\" aria-pressed=\"${!!S.kw}\">자동</button><button data-km=\"0\" aria-pressed=\"${!S.kw}\">직접</button></div>`}${S.mode=='b'?'':`<button class=\"pnb\" data-pen=\"u\" aria-pressed=\"${PEN=='u'}\" aria-label=\"밑줄 긋기\" title=\"밑줄\">"+U+"</button><button class=\"pnb\" data-pen=\"h\" aria-pressed=\"${PEN=='h'}\" aria-label=\"형광펜 칠하기\" title=\"형광펜\">"+H+"</button><button class=\"pcl\" data-pundo=\"${a.i}\" ${UND[a.i]&&UND[a.i].length?'':'disabled'} aria-label=\"직전에 칠한 것 되돌리기\">실행취소</button><button class=\"pcl\" data-pclr=\"${a.i}\" ${S.hl&&S.hl[a.i]?'':'disabled'} aria-label=\"이 조문에 칠한 밑줄·형광펜 모두 지우기\">초기화</button>`}</div>${S.mode=='b'&&S.bk=='d'&&!a.b.some((b,j)=>ks(a,j).length)?`<p class=\"note pnh\">직접 빈칸이에요. 조문에서 형광펜으로 칠한 곳이 빈칸이 되는데, 이 조문은 아직 칠한 곳이 없어요.</p>`:''}${PEN&&S.mode!='b'?`<p class=\"note pnh\">${PEN=='u'?'밑줄':'형광펜'} 켜짐. 글자를 문질러 칠하고, 칠한 곳을 다시 문지르거나 누르면 지워져요.</p>`:''}`}</div>`}")
    r("open=new Set;shown=new Set;edit=0;SF=''","open=new Set;shown=new Set;edit=0;UND={};SF=''")
    r("[data-r],[data-m]","[data-r],[data-km],[data-bk],[data-pclr],[data-pundo],[data-pen],[data-m]")
    r("else if(d.r){const[i,r]=","else if(d.km){S.kw=d.km=='1';save();list()}else if(d.bk){S.bk=d.bk;shown=new Set;save();all()}else if(d.pclr){pPush(+d.pclr);delete S.hl[d.pclr];save();one(+d.pclr)}else if(d.pundo){const st=UND[d.pundo];if(st&&st.length){const v=JSON.parse(st.pop());if(v)S.hl[d.pundo]=v;else delete S.hl[d.pundo];save();one(+d.pundo)}}else if(d.pen){PEN=PEN==d.pen?'':d.pen;document.body.classList.toggle('pen',!!PEN);for(const i of open)one(i)}else if(d.r){const[i,r]=")
    # 그리기 동작
    r("<span>중요도</span>${[1,2,3,0].map(r=>`<button class=\"c${r}\" data-r=\"${a.i}-${r}\" aria-pressed=\"${rk(a)==r}\">${r?r+'순위':'없음'}</button>`).join('')}","")
    r("return `<div class=\"bd\">${h}${a.t=='(삭제)'?'':`<div class=\"rkr\"","return `<div class=\"bd\">${S.mode=='b'||a.t=='(삭제)'?'':`<div class=\"rkt\" role=\"group\" aria-label=\"중요도\"><span>중요도</span>${[1,2,3,0].map(r=>`<button class=\"c${r}\" data-r=\"${a.i}-${r}\" aria-pressed=\"${rk(a)==r}\">${r?r+'순위':'없음'}</button>`).join('')}</div>`}${h}${a.t=='(삭제)'?'':`<div class=\"rkr\"")
    r('<div class="rs"><span>중요도</span>${[1,2,3,0].map(r=>`<button class="c${r}" data-r="${a.i}-${r}" aria-pressed="${rk(a)==r}">${RN[r]}</button>`).join(\'\')}</div>','${S.mode==\'b\'?\'\':`<div class="rs"><span>중요도</span>${[1,2,3,0].map(r=>`<button class="c${r}" data-r="${a.i}-${r}" aria-pressed="${rk(a)==r}">${RN[r]}</button>`).join(\'\')}</div>`}')
    r("<summary>중요도, 메모, 빈칸 편집</summary>","<summary>${S.mode=='b'?'메모, 빈칸 편집':'중요도, 메모, 빈칸 편집'}</summary>")
    j=s.rindex('}',0,s.rindex('</script>'))
    s=s[:j]+r"""
var PEN='',PD=null,UND={};const pPush=i=>{(UND[i]||(UND[i]=[])).push(JSON.stringify((S.hl||{})[i]??null));if(UND[i].length>50)UND[i].shift()};
const pOff=(el,x,y)=>{let g=null;if(document.caretPositionFromPoint){const q=document.caretPositionFromPoint(x,y);if(q&&q.offsetNode){g=document.createRange();g.setStart(q.offsetNode,q.offset)}}if(!g&&document.caretRangeFromPoint)g=document.caretRangeFromPoint(x,y);if(!g||!el.contains(g.startContainer))return -1;const w=document.createRange();w.selectNodeContents(el);w.setEnd(g.startContainer,g.startOffset);return w.toString().length};
const pRange=(el,s,e)=>{const r=document.createRange(),tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let p=0,n,a=0;while(n=tw.nextNode()){const l=n.data.length;if(!a&&s<=p+l){r.setStart(n,s-p);a=1}if(a&&e<=p+l){r.setEnd(n,e-p);return r}p+=l}return null};
const pPrev=()=>{if(!window.CSS||!CSS.highlights)return;CSS.highlights.delete('pv');if(PD&&PD.c!=PD.o){const r=pRange(PD.el,Math.min(PD.o,PD.c),Math.max(PD.o,PD.c));if(r)CSS.highlights.set('pv',new Highlight(r))}};
document.addEventListener('pointerdown',e=>{if(!PEN||S.mode=='b'||e.button>0)return;const el=e.target.closest('[data-tx]');if(!el)return;const o=pOff(el,e.clientX,e.clientY);if(o<0)return;e.preventDefault();PD={el,o,c:o};try{el.setPointerCapture(e.pointerId)}catch(x){}});
document.addEventListener('pointermove',e=>{if(!PD)return;const c=pOff(PD.el,e.clientX,e.clientY);if(c>=0&&c!=PD.c){PD.c=c;pPrev()}});
const pEnd=()=>{if(!PD)return;const{el,o,c}=PD;PD=null;pPrev();const x=el.textContent,[i,j]=el.dataset.tx.split('-').map(Number),T=PEN,snap=JSON.stringify((S.hl||{})[i]??null);let s=Math.min(o,c),e=Math.max(o,c);
const H=S.hl||(S.hl={}),A=H[i]||(H[i]={}),L=(A[j]||[]).slice();
if(s==e){const m=L.find(([a,b,t])=>t==T&&a<=s&&s<=b&&(a<s||s<b));if(m)L.splice(L.indexOf(m),1);else{while(s>0&&!/\s/.test(x[s-1]))s--;while(e<x.length&&!/\s/.test(x[e]))e++;if(s==e)return;L.push([s,e,T])}}
else{while(s<e&&/\s/.test(x[s]))s++;while(e>s&&/\s/.test(x[e-1]))e--;if(s==e)return;const has=c=>L.some(([a,b,t])=>t==T&&a<=c&&c<b);let full=true;for(let q=s;q<e;q++)if(!/\s/.test(x[q])&&!has(q)){full=false;break}
const O=L.filter(([a,b,t])=>t!=T),M=L.filter(([a,b,t])=>t==T);L.length=0;L.push(...O);
if(full){for(const[a,b]of M){if(a<s)L.push([a,Math.min(b,s),T]);if(b>e)L.push([Math.max(a,e),b,T])}}
else{let a0=s,b0=e;for(const[a,b]of M){if(b<a0||a>b0)L.push([a,b,T]);else{a0=Math.min(a0,a);b0=Math.max(b0,b)}}L.push([a0,b0,T])}}
(UND[i]||(UND[i]=[])).push(snap);L.sort((p,q)=>p[0]-q[0]);if(L.length)A[j]=L;else delete A[j];if(!Object.keys(A).length)delete H[i];save();one(i)};
document.addEventListener('pointerup',pEnd);document.addEventListener('pointercancel',()=>{PD=null;pPrev()});
document.addEventListener('click',e=>{if(PEN&&S.mode!='b'&&e.target.closest('[data-tx]')){e.preventDefault();e.stopPropagation()}},true);
"""+s[j:]
    j=s.rindex('</style>')
    s=s[:j]+""".mu{text-decoration:underline 2.5px light-dark(#1a3fcf,#8fa8ff);text-underline-offset:4px;text-decoration-skip-ink:none}.mh{background:light-dark(#fff07a,#6b5a00);border-radius:2px;box-decoration-break:clone;-webkit-box-decoration-break:clone}::highlight(pv){background:light-dark(#fff07a99,#6b5a0099)}
.pnt{display:flex;align-items:center;flex-wrap:wrap;gap:6px;margin-left:auto}.pnt>*,.pnt button{white-space:nowrap;flex-shrink:0}.pnt>span{font-size:14px;font-weight:600;color:var(--sub)}.kmo{display:flex;gap:2px;background:var(--soft);border-radius:10px;padding:2px}.rkr .kmo button{min-height:36px;padding:0 10px;font-size:14px}.rkr .kmo [aria-pressed=true]{background:var(--card)!important;color:var(--ink)!important;box-shadow:0 1px 3px #0003}
.rkr .pnb{width:40px;padding:0;display:grid;place-items:center}.pnb svg{width:21px;height:21px}.rkr .pnb[data-pen=h][aria-pressed=true]{background:light-dark(#f5d400,#c9b000)!important;color:#222!important}.pnh{width:100%;margin:2px 0 0}.rkr .pcl{padding:0 12px;font-size:14px}.rkr .pcl:disabled{opacity:.4}
.rkr:empty{display:none}.pnt{margin-left:0}
.rkt{display:flex;align-items:center;justify-content:flex-end;gap:6px;margin:0 0 12px}.rkt span{font-size:14px;font-weight:600;color:var(--sub);margin-right:4px}
.rkt button{min-height:36px;padding:0 12px;border-radius:10px!important;background:var(--soft)!important;color:var(--ink)!important;border:0!important;font-weight:600;font-size:14px}
.rkt [aria-pressed=true]{background:var(--c,var(--ink))!important;color:var(--card)!important}.rkt .c0[aria-pressed=true]{background:var(--ink)!important}
article.a{position:relative}
@media(min-width:700px){.rkt{position:absolute;top:10px;right:16px;margin:0;z-index:1}.a:has(.rkt) .h .st{visibility:hidden}.a:has(.rkt) .h .ti{padding-right:330px}}
body.pen [data-tx]{touch-action:none;-webkit-user-select:none;user-select:none;cursor:crosshair}
@media(max-width:600px){.pnt{margin-left:0;width:100%}}
"""+s[j:]
    return s
