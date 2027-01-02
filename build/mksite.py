# 플레이스토어(TWA)용 사이트 만들기: site/ 에 index.html + d/ + PWA 파일
import os,shutil,time,re
W=os.environ.get('JW',os.path.expanduser('~/work'));O=os.environ.get('JO',os.path.join(W,'site'))
if os.path.exists(O):
    for n in os.listdir(O):
        if n=='.git':continue
        p=os.path.join(O,n);shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
else: os.makedirs(O)
s=open(os.path.join(W,'index.html'),encoding='utf-8').read()
s=s.replace('<title>조문 암기 데모</title>','<title>조문 암기</title>',1)
head='<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#3182f6"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">'
assert s.count('<head><meta charset="utf-8">')==1
s=s.replace('<head><meta charset="utf-8">','<head><meta charset="utf-8">'+head,1)
reg="<script>if('serviceWorker'in navigator&&location.protocol=='https:')addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>"
i=s.rindex('</body>');s=s[:i]+reg+s[i:]
open(os.path.join(O,'index.html'),'w',encoding='utf-8').write(s)
shutil.copytree(os.path.join(W,'d'),os.path.join(O,'d'),ignore=lambda d,ns:[n for n in ns if re.fullmatch(r'[lr]\d+\.json',n)])  # 앱은 lc/rc 묶음만 씀
for n in os.listdir(os.path.join(W,'pwa')):
    q=os.path.join(W,'pwa',n);shutil.copytree(q,os.path.join(O,n)) if os.path.isdir(q) else shutil.copy(q,O)
sw=open(os.path.join(O,'sw.js')).read().replace('__VER__',time.strftime('%Y%m%d%H%M'))
open(os.path.join(O,'sw.js'),'w').write(sw)
open(os.path.join(O,'.nojekyll'),'w').write('')
print('ok',sum(os.path.getsize(os.path.join(dp,f)) for dp,_,fs in os.walk(O) if '.git' not in dp for f in fs)//1024,'KB')
