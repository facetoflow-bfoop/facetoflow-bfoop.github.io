# 펼친 카드만 넓게, 마인드맵 두 손가락 확대·축소
def run(t):
    s=t
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
    r('<div class="hs" id="hs" tabindex="0" aria-label="가로 구조도"></div>','<div class="hs" id="hs" tabindex="0" aria-label="가로 구조도. 두 손가락으로 확대, 축소할 수 있어요"></div><button class="zr" id="zr" hidden>원래 크기로</button>')
    i=s.index('function lhead(){')
    s=s[:i]+r'''let ZM=1;const zset=(z,mx,my)=>{const hs=$('hs'),hz=hs.querySelector('.hz');if(!hz)return;z=Math.min(2.5,Math.max(.35,z));const R=hs.getBoundingClientRect(),o=ZM,cx=(hs.scrollLeft+mx-R.left)/o,top0=hz.getBoundingClientRect().top,cy=(my-top0)/o;ZM=z;hs.style.setProperty('--z',z);hs.scrollLeft=cx*z-(mx-R.left);scrollBy(0,hz.getBoundingClientRect().top+cy*z-my);$('zr').hidden=Math.abs(z-1)<.03};
{const hs=$('hs'),P=new Map;let d0=0,z0=1,pin=0;const dist=()=>{const[a,b]=[...P.values()];return Math.hypot(a.x-b.x,a.y-b.y)},mid=()=>{const[a,b]=[...P.values()];return[(a.x+b.x)/2,(a.y+b.y)/2]};
hs.addEventListener('pointerdown',e=>{if(e.pointerType!='touch')return;P.set(e.pointerId,{x:e.clientX,y:e.clientY});if(P.size==2){d0=dist();z0=ZM;pin=Date.now()}});
hs.addEventListener('pointermove',e=>{if(!P.has(e.pointerId))return;P.set(e.pointerId,{x:e.clientX,y:e.clientY});if(P.size==2&&d0){e.preventDefault();const[m,n]=mid();zset(z0*dist()/d0,m,n);pin=Date.now()}},{passive:false});
const end=e=>{P.delete(e.pointerId);if(P.size<2)d0=0};['pointerup','pointercancel','pointerleave'].forEach(t=>hs.addEventListener(t,end));
hs.addEventListener('click',e=>{if(Date.now()-pin<350){e.stopPropagation();e.preventDefault()}},true);
hs.addEventListener('wheel',e=>{if(!e.ctrlKey)return;e.preventDefault();zset(ZM*Math.exp(-e.deltaY/300),e.clientX,e.clientY)},{passive:false});
$('zr').onclick=()=>{const R=$('hs').getBoundingClientRect();zset(1,R.left+R.width/2,innerHeight/2)}}
'''+s[i:]
    r("SEL2=0;peek=new Set;shut=new Set;IX='';EXP.clear();","SEL2=0;peek=new Set;shut=new Set;IX='';EXP.clear();ZM=1;$('hs').style.setProperty('--z',1);$('zr').hidden=true;")
    r("n*(D[0]?.n?74:34)","n*(D[0]?.n?104:64)")
    j=s.rindex('</style>');s=s[:j]+'''
#hs{touch-action:pan-x pan-y}#hs .hz{zoom:var(--z,1)}
.zr{position:fixed;right:16px;bottom:calc(20px + env(safe-area-inset-bottom,0px));z-index:18;min-height:44px;padding:0 16px;border-radius:999px!important;background:var(--ink);color:var(--card);font-weight:700;font-size:15px;box-shadow:0 6px 18px #0003}.zr[hidden]{display:none}
.hz.sm .cols>div:has(.xp) .lw{width:62px}.hz.big .cols>div:has(.xp) .lw{width:200px}.cols>div:has(.xp)>.cb,.cols>div:has(.xp)>.sb,.cols>div:has(.xp)>div>.sb{max-width:var(--cw,200px)}.hz.sm{--cw:62px}.hz.sm .lw>button:first-child{min-width:32px}
'''+s[j:]
    return s
