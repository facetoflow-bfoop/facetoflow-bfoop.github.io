# sums/<법이름>.json 의 요약(y 쉬운 설명, g 포인트, m 핵심)을 조각 파일에 넣고 idx f=1
import json,glob,os
idx=json.load(open('idx.json'));ch={}
for p in sorted(glob.glob('sums/*.json')):
    n=os.path.basename(p)[:-5];S=json.load(open(p))
    x=[x for x in idx if x['n']==n][0];f=f"d/lc{x['l']}.json"
    if f not in ch:ch[f]=json.load(open(f))
    A=ch[f][str(x['q'])]['a'];hit=0
    for a in A:
        v=S.get(str(a['i']))
        if v:a['y']=v['y'];a['g']=v.get('g',[]);a['m']=v.get('m',[]);hit+=1
    live=[a for a in A if a['t']!='(삭제)' and a['b']]
    miss=[a['i'] for a in live if str(a['i']) not in S]
    print(n,'넣음',hit,'빠짐',miss[:10]);x['f']=1
for f,d in ch.items():json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(idx,open('idx.json','w'),ensure_ascii=False,separators=(',',':'))
print('바뀐 조각',list(ch))
