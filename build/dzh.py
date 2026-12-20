# 두문자: 호(줄)마다 끝에 그 줄 두문자 붙이기 + 위 두문자 칸을 줄별로 나눔(동그라미 있는 줄이 2개 이상일 때)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("function dzl(a){if(S.mco===false)return '';const M=(S.hl||{})[a.i]||{},o=[];",
      r"""function dzj(a,j){const M=((S.hl||{})[a.i]||{})[j];if(!M)return [];const x=(a.b[j]||{}).x||'',o=[];for(const[s,e,t]of M.slice().sort((p,q)=>p[0]-q[0]))if(t=='c')for(let c=s;c<Math.min(e,x.length);c++)if(!/\s/.test(x[c]))o.push(x[c]);return o}
function dzJ(a){return a.b.map((b,j)=>j).filter(j=>!a.b[j].f&&dzj(a,j).length)}
function dzt(a,j){if(S.mco===false||S.mode=='b'||dzJ(a).length<2)return '';const o=dzj(a,j);return o.length?`<em class="dzt" aria-label="두문자">${E(o.join(''))}</em>`:''}
function dzl(a){if(S.mco===false)return '';const JJ=dzJ(a);if(JJ.length>=2){const n=JJ.reduce((t,j)=>t+dzj(a,j).length,0),cl=(S.dzc||{})[a.i];return `<details class="dzl" data-dz="${a.i}" ${cl?'':'open'}><summary>두문자 <small>${n}자</small></summary><div class="dzr">${JJ.map(j=>`<p><b>${E(a.b[j].l||'')}</b><span>${dzj(a,j).map(E).join('<i>·</i>')}</span></p>`).join('')}</div></details>`}
const M=(S.hl||{})[a.i]||{},o=[];""")
    r('<div data-tx="${a.i}-${j}">${txt(a,j)}</div></div>`).join(\'\');','<div class="lx"><span data-tx="${a.i}-${j}">${txt(a,j)}</span>${dzt(a,j)}</div></div>`).join(\'\');')
    r("<div>${ptx(a,j)}</div></div>`).join('')+(a.z||[])","<div>${ptx(a,j)}${dzt(a,j)}</div></div>`).join('')+(a.z||[])")
    j=s.rindex('</style>');s=s[:j]+"""
.dzt{font-style:normal;margin-left:8px;padding:1px 7px;border-radius:8px;font-size:.8em;font-weight:700;letter-spacing:.04em;color:light-dark(#15803d,#5ee08a);background:light-dark(#15803d14,#5ee08a1f);white-space:nowrap;user-select:none}
.dzr{padding:0 0 10px}.dzr p{display:grid;grid-template-columns:30px 1fr;margin:0 0 4px;font-size:17px;font-weight:700;line-height:1.5;word-break:keep-all}.dzr p b{color:var(--sub);font-weight:600}.dzr p i{font-style:normal;color:var(--sub);margin:0 3px;font-weight:400}
"""+s[j:]
    return s
