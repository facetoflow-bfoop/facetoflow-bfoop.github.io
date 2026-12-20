# 전체 키워드(끄면 자동 키워드+직접 밑줄·형광펜 모두 숨김), 전체 두문자(동그라미 숨김), 조문 위 두문자 줄(접기)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r('<label><input type="checkbox" id="kw">전체 키워드</label>','<div class="opc"><label><input type="checkbox" id="kwo">전체 키워드</label><label class="tgl"><input type="checkbox" id="mco"><span>전체 두문자</span></label></div>')
    r(";$('kw').checked=S.kw}",";$('kwo').checked=S.kwo!==false;$('mco').checked=S.mco!==false}")
    r("if(t.id=='kw'||t.id=='mm'){","if(t.id=='kwo'||t.id=='mco'){S[t.id]=t.checked;save();list();return}if(t.id=='kw'||t.id=='mm'){")
    r("const PF=['mode','kw','mm','view','full','bk']","const PF=['mode','kw','mm','view','full','bk','kwo','mco']")
    r("hl:{},bk:'a',rf:[]}","hl:{},bk:'a',rf:[],dzc:{}}")
    r("if(K[p]>=0&&S.kw)c.push('k w');if(f[p]&1)c.push('mu');if(f[p]&2)c.push('mh');if(f[p]&4&&!/\\s/.test(x[p]))c.push('mc');",
      "const KO=S.kwo!==false;if(K[p]>=0&&S.kw&&KO)c.push('k w');if(f[p]&1&&KO)c.push('mu');if(f[p]&2&&KO)c.push('mh');if(f[p]&4&&S.mco!==false&&!/\\s/.test(x[p]))c.push('mc');")
    r("</div>`}${h}${a.t=='(삭제)'","</div>`}${ed?'':dzl(a)}${h}${a.t=='(삭제)'")
    r("function body(a){",r"""function dzl(a){if(S.mco===false)return '';const M=(S.hl||{})[a.i]||{},o=[];for(const j of Object.keys(M).map(Number).sort((p,q)=>p-q)){const x=(a.b[j]||{}).x||'';for(const[s,e,t]of M[j].slice().sort((p,q)=>p[0]-q[0]))if(t=='c')for(let c=s;c<Math.min(e,x.length);c++)if(!/\s/.test(x[c]))o.push(x[c])}
if(!o.length)return '';const cl=(S.dzc||{})[a.i];return `<details class="dzl" data-dz="${a.i}" ${cl?'':'open'}><summary>두문자 <small>${o.length}자</small></summary><p>${o.map(E).join('<i>·</i>')}</p></details>`}
document.addEventListener('toggle',e=>{const d=e.target;if(!d.dataset||!d.dataset.dz)return;S.dzc=S.dzc||{};if(d.open)delete S.dzc[d.dataset.dz];else S.dzc[d.dataset.dz]=1;save()},true);
function body(a){""")
    r(".join('')}</div>`+a.b.map((b,j)=>b.f?'':`<div class=\"l v${b.v}",".join('')}</div>`+dzl(a)+a.b.map((b,j)=>b.f?'':`<div class=\"l v${b.v}")
    j=s.rindex('</style>');s=s[:j]+"""
#pbd .dzl{margin-top:12px}
:is(.rkt,#pbd) :is([data-r],[data-pr])[aria-pressed=false]{color:var(--ink)!important}
.opc{display:flex;flex-direction:column;gap:0}.opc label{min-height:34px!important}
.dzl{margin:0 0 12px;border:1.5px solid light-dark(#15803d55,#5ee08a55);border-radius:12px;padding:0 12px;background:light-dark(#15803d0d,#5ee08a12)}
.dzl summary{min-height:40px;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:700;color:light-dark(#15803d,#5ee08a);cursor:pointer;list-style:none}.dzl summary::-webkit-details-marker{display:none}
.dzl summary::after{content:"";margin-left:auto;width:8px;height:8px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;rotate:45deg;translate:0 -2px;transition:rotate .15s}.dzl:not([open]) summary::after{rotate:-45deg;translate:0 0}
.dzl summary small{font-weight:500;color:var(--sub)}.dzl p{margin:0 0 12px;font-size:20px;font-weight:700;letter-spacing:.02em;word-break:keep-all;line-height:1.5}.dzl p i{font-style:normal;color:var(--sub);margin:0 4px;font-weight:400}
"""+s[j:]
    return s
