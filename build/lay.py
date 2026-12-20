# 조문·빈칸·요약 목록 윗부분 정리: 설명 문구 숨김, 제목 옆 진행률, 키워드·두문자·순위 칩 한 줄 가로 스크롤
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r('<h1 id="lh1"></h1><p id="lp"></p>','<div class="lhr"><h1 id="lh1"></h1><span id="lpg"></span></div><p id="lp"></p>')
    r('<span>전체 키워드</span>','<span>키워드</span>')
    r('<span>전체 두문자</span>','<span>두문자</span>')
    r('try{fpSet()}catch(e){}','try{fpSet()}catch(e){}try{lpgU()}catch(e){}')
    r("function more(){",r"""function lpgU(){const e=document.getElementById('lpg');if(!e)return;if(!LF||!live.length){e.textContent='';return}const n=live.length,d=Math.min(n,live.filter(a=>(S.done||{})[a.i]=='o').length);e.textContent=`${n}개 조문 · ${Math.round(d*100/n)}% 외움`}
setTimeout(()=>{const o=document.querySelector('#v-list .opc'),f=document.getElementById('rfL');if(o&&f){o.append(f)}const l=document.getElementById('list');if(l)new MutationObserver(lpgU).observe(l,{childList:true});lpgU()},0);
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
#v-list #lp{display:none}
#v-list .top .w{padding-bottom:10px}
.lhr{display:flex;align-items:baseline;flex-wrap:wrap;gap:2px 10px}
#v-list .top h1{font-size:23px;margin:0}
#lpg{font-size:13px;font-weight:700;color:var(--sub);white-space:nowrap}
#v-list .opt{padding-top:10px;gap:8px}
#v-list .opc{flex-wrap:nowrap!important;overflow-x:auto;scrollbar-width:none;width:100%;padding-bottom:2px;gap:6px!important}
#v-list .opc::-webkit-scrollbar{display:none}
#v-list .opc>*,#v-list .opc button,#v-list .opc label{flex:none!important;white-space:nowrap}
#v-list .opc .rfb,#v-list .opc .rfb>div{display:contents}
#v-list .opc .rfb button{min-height:36px}
#v-list .opc .tgl{padding:0 12px}
"""+s[j:]
    return s
