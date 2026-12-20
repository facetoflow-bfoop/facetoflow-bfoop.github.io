# 설정: 내 기록 내보내기/불러오기 (jomun- 로 시작하는 저장값 전부를 파일 하나로)
def run(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
    r("${colset()}","${colset()}${bakset()}")
    r("[data-rf],","[data-rf],[data-bx],[data-bi],")
    r("if('ucr'in d){","if('bx'in d){bakOut();return} if('bi'in d){$('bif').click();return} if('ucr'in d){")
    r("function more(){",r"""const bKeys=()=>{const o=[];for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k&&k.startsWith('jomun-'))o.push(k)}return o.sort()};
function bakset(){let n=0;try{n=bKeys().filter(k=>k!='jomun-ui').length}catch(e){}return `<div class="tc bak"><p class="lb">내 기록</p><p class="sm">중요도, 밑줄·형광펜·동그라미, 메모, 맞음/틀림, 설정을 파일 하나로 저장해요. 폰을 바꾸거나 앱을 지우기 전에 내보내 두세요.</p><p class="sm bkn">기록 있는 법 ${n}개</p><div class="bkb"><button data-bx="">내보내기</button><button data-bi="">불러오기</button></div><input type="file" id="bif" accept=".json,application/json" hidden><p class="sm" id="bkm" role="status"></p></div>`}
function bakOut(){save();const data={};for(const k of bKeys())data[k]=localStorage.getItem(k);const d=new Date(),p=n=>String(n).padStart(2,'0'),nm=`조문암기_기록_${d.getFullYear()}${p(d.getMonth()+1)}${p(d.getDate())}.json`;
const txt=JSON.stringify({app:'jomun',v:1,at:d.toISOString(),data}),m=$('bkm'),say=t=>{if(m)m.textContent=t};
if(window.claude&&claude.use){(DLP||(DLP=claude.use('downloads'))).then(dl=>{if(!dl){say('이 화면에서는 파일을 내보낼 수 없어요.');return}return dl.save({filename:nm,data:txt}).then(()=>say(`${nm} 파일로 내보냈어요.`),e=>say(e&&e.code=='declined'?'내보내기를 취소했어요.':e&&e.code=='rate_limited'?'잠시 뒤에 다시 눌러 주세요.':'이 화면에서는 파일을 내보낼 수 없어요.'))});return}
const b=new Blob([txt],{type:'application/json'}),u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download=nm;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),3000);say(`${nm} 파일로 내보냈어요.`)}
var DLP=null;
document.addEventListener('change',e=>{if(e.target.id!='bif')return;const f=e.target.files[0];e.target.value='';if(!f)return;const m=$('bkm');f.text().then(t=>{let j;try{j=JSON.parse(t)}catch(x){j=null}
if(!j||j.app!='jomun'||!j.data||typeof j.data!='object'||!Object.keys(j.data).every(k=>k.startsWith('jomun-')&&typeof j.data[k]=='string')){if(m)m.textContent='이 앱에서 내보낸 기록 파일이 아니에요.';return}
const n=Object.keys(j.data).filter(k=>k!='jomun-ui').length;cfm('기록을 불러올까요?',`지금 기록은 지워지고, 파일의 기록(법 ${n}개)으로 바뀌어요.`,()=>{try{for(const k of bKeys())localStorage.removeItem(k);for(const[k,v]of Object.entries(j.data))localStorage.setItem(k,v)}catch(x){if(m)m.textContent='불러오지 못했어요. 저장 공간을 확인해 주세요.';return}location.hash='more';location.reload()},$('mr').querySelector('[data-bi]'))})});
function more(){""")
    j=s.rindex('</style>');s=s[:j]+"""
.bak .sm{margin:0 0 8px}.bak .bkn{color:var(--sub)}.bkb{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:6px}.bkb button{min-height:46px;border-radius:12px!important;font-size:15px;font-weight:700;border:1.5px solid var(--line)!important;background:var(--card)!important;color:var(--ink)!important}
.bkb [data-bx]{background:var(--ink)!important;color:var(--card)!important;border-color:var(--ink)!important}#bkm:empty{display:none}#bkm{margin-top:10px;font-weight:600}
"""+s[j:]
    return s
