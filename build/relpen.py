# 연결된 시행령·시행규칙(조문 아래 칸)에도 밑줄·형광펜·동그라미: 가짜 조번호(종류*1e7+조) 로 S.hl에 저장
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("""${y.b.map(b=>`<div class="l${b.l?'':' n'}">${b.l?`<span>${b.l}</span>`:''}<div ${b.p?'class="pre"':''}>${E(b.x)}</div></div>`).join('')}""","""${relH(y,a.i)}""")
    r('<details class="rel"><summary>${y.k} ${lab(y)} (${E(y.t)})</summary><div>${relH(y,a.i)}','<details class="rel"${RO.has(a.i+"_"+y.k+y.i)?" open":""} data-ro="${a.i}_${y.k}${y.i}"><summary>${y.k} ${lab(y)} (${E(y.t)})</summary><div>${relH(y,a.i)}')
    r("function one(i){const e=$('a'+i);","function one(i){if(+i>=1e7)i=RZ.get(+i)||i;const e=$('a'+i);")
    r("function more(){",r"""const RO=new Set,RZ=new Map,RZK={'시행령':1,'시행규칙':2,'행정소송규칙':3,'위임한 법률':4};
function relH(y,pi){const sid=(RZK[y.k]||5)*1e7+y.i,z={i:sid,b:y.b.map(b=>({...b,k:[]}))};RZ.set(sid,pi);return z.b.map((b,j)=>`<div class="l${b.l?'':' n'}">${b.l?`<span>${b.l}</span>`:''}<div class="lx${b.p?' pre':''}"><span data-tx="${sid}-${j}">${txt(z,j)}</span></div></div>`).join('')}
document.addEventListener('toggle',e=>{const d=e.target;if(d.dataset&&d.dataset.ro)d.open?RO.add(d.dataset.ro):RO.delete(d.dataset.ro)},true);
function more(){""")
    j=s.rindex('</style>');s=s[:j]+'@media (max-width:820px){body.prl-on #list .rel{margin-right:44px}}'+s[j:]
    return s
