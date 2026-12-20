# 마인드맵 + 팝업에 중요도 체크
def run(s):
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,a[:60];s=s.replace(a,b)
    r("$('pbd').innerHTML=`<p class=\"pmeta\">${E(sec(a))}${live.some(x=>rk(x))&&rk(a)?' · '+RN[rk(a)]:''}</p>`+",
      "$('pbd').innerHTML=`<p class=\"pmeta\">${E(sec(a))}</p><div class=\"rkr prk\" role=\"group\" aria-label=\"중요도\"><span>중요도</span>${[1,2,3,0].map(r=>`<button class=\"c${r}\" data-pr=\"${a.i}-${r}\" aria-pressed=\"${rk(a)==r}\">${r?r+'순위':'없음'}</button>`).join('')}</div>`+")
    r("[data-r],[data-km]","[data-r],[data-pr],[data-km]")
    r("if('pc'in d){popx();return}","if('pc'in d){popx();return} if(d.pr){const[i,r]=d.pr.split('-').map(Number);S.rank[i]=r;save();const h=$('hs'),x=h?h.scrollLeft:0,y=h?h.scrollTop:0,wy=scrollY,pb=$('pbd').scrollTop;bars();tools();map();if(h){h.scrollLeft=x;h.scrollTop=y}scrollTo(scrollX,wy);pop(i);$('pbd').scrollTop=pb;document.querySelector(`#pbd [data-pr=\"${i}-${r}\"]`)?.focus({preventScroll:true});return}")
    r("+a.b.filter(b=>!b.f).map(b=>`<div class=\"l v${b.v}${b.l?'':' n'}\">${b.l?`<span>${b.l}</span>`:''}<div${b.p?' class=\"pre\"':''}>${E(b.x)}</div></div>`).join('')+(a.z||[])",
      "+a.b.map((b,j)=>b.f?'':`<div class=\"l v${b.v}${b.l?'':' n'}\">${b.l?`<span>${b.l}</span>`:''}<div>${ptx(a,j)}</div></div>`).join('')+(a.z||[])")
    r("function pop(i){","const ptx=(a,j)=>{const m=S.mode,ed=edit;S.mode='o';edit=0;try{return txt(a,j)}finally{S.mode=m;edit=ed}};function pop(i){")
    # 마인드맵: + 버튼 없애고 조문 누르면 팝업
    r("function leaf(a){const h=leaf0(a);","function leaf(a){return leaf0(a);const h=leaf0(a);")
    r("if(d.n){const x=$('hs').scrollLeft;SEL2=SEL2==d.n?0:+d.n;horiz();info();$('hs').scrollLeft=x;document.querySelector(`[data-n=\"${d.n}\"]`)?.focus({preventScroll:true});return}","if(d.n){pop(+d.n);return}")
    r("return}MY=scrollY;SF='';F='all';S.mode='o';Q=$('q').value='';open.add(i);J=i;bars();tools();list();location.hash='list';return}","return}if(!$('v-map').hidden){pop(i);return}MY=scrollY;SF='';F='all';S.mode='o';Q=$('q').value='';open.add(i);J=i;bars();tools();list();location.hash='list';return}")
    j=s.rindex('</style>');s=s[:j]+".prk{margin:4px 0 14px;padding-top:0;border-top:0}\n"+s[j:]
    return s
