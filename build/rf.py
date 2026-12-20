# 마인드맵·조문·빈칸 공통: 전체보기 / 1·2·3순위 골라 보기 (S.rf, 법마다 저장)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("mode:'b',kw:true,mm:true,hl:{},bk:'a'}","mode:'b',kw:true,mm:true,hl:{},bk:'a',rf:[]}")
    r("DP=()=>PTS.length?D.filter(a=>a.p==PT):D,","DP=()=>PTS.length?D.filter(a=>a.p==PT):D,RFS=()=>S.rf||[],DPF=()=>{const l=DP();return RFS().length?l.filter(a=>a.t!='(삭제)'&&RFS().includes(rk(a))):l},")
    r("function horiz(){const X=DP()","function horiz(){const X=DPF()")
    r("info();const X=DP(),","info();const X=DPF(),")
    r("const l=DP().filter(a=>a.t!='(삭제)')","const l=DPF().filter(a=>a.t!='(삭제)')",2)
    r('<div class="hs" id="hs"','<div class="rfb" id="rfM"></div><div class="hs" id="hs"')
    r('<div id="nxs"></div><div id="list"></div>','<div class="rfb" id="rfL"></div><div id="nxs"></div><div id="list"></div>')
    r("function map(){","function rfb(){const f=RFS(),c=r=>live.filter(a=>rk(a)==r).length,h=`<div role=\"group\" aria-label=\"순위로 골라 보기\"><button data-rf=\"all\" aria-pressed=\"${!f.length}\">전체보기</button>${[1,2,3].map(r=>`<button class=\"c${r}\" data-rf=\"${r}\" aria-pressed=\"${f.includes(r)}\"><i aria-hidden=\"true\"></i>${r}순위 <small>${c(r)}</small></button>`).join('')}</div>`;for(const k of['rfM','rfL']){const e=$(k);if(e)e.innerHTML=h}}\nfunction map(){rfb();if(RFS().length&&!DPF().length){$('hs').hidden=false;$('tree').hidden=true;$('info').hidden=true;$('hs').innerHTML='<p class=\"none\">고른 순위에 해당하는 조문이 없어요. 조문에서 중요도를 표시하거나 전체보기를 눌러 주세요.</p>';return}")
    r("function list(){const n=","function list(){rfb();const RF=IN3?[]:RFS(),n=")
    r("if(SF&&sec(a)!=SF)continue;if(F=='x'","if(SF&&sec(a)!=SF)continue;if(RF.length&&(del||!RF.includes(rk(a))))continue;if(F=='x'")
    r("$('list').innerHTML=h||`<p class=\"none\">${F=='x'?","$('list').innerHTML=h||`<p class=\"none\">${RF.length?'고른 순위에 해당하는 조문이 없어요. 중요도를 표시하거나 전체보기를 눌러 주세요.':F=='x'?")
    r("[data-r],[data-pr],","[data-r],[data-pr],[data-rf],")
    r("if('pc'in d){popx();return}","if(d.rf){let f=[...RFS()];if(d.rf=='all')f=[];else{const r=+d.rf;f=f.includes(r)?f.filter(x=>x!=r):[...f,r].sort()}S.rf=f;save();if(!$('v-map').hidden){map();scrollTo(0,0)}else{list()}return} if('pc'in d){popx();return}")
    j=s.rindex('</style>');s=s[:j]+"""
#lg{display:none!important}
.rfb>div{display:flex;flex-wrap:wrap;gap:5px;padding:10px 0 6px}.rfb button{min-height:38px;padding:0 10px;border-radius:19px!important;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--ink)!important;font-size:14px;font-weight:600;display:inline-flex;align-items:center;gap:6px}
.rfb button small{font-size:12px;color:var(--sub);font-weight:500}.rfb button i{width:10px;height:10px;border-radius:50%;background:var(--c,var(--sub))}
.rfb [aria-pressed=true]{border-color:var(--ink)!important;background:var(--ink)!important;color:var(--card)!important}.rfb [aria-pressed=true] small{color:inherit;opacity:.75}
"""+s[j:]
    return s
