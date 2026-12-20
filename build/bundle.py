import json,os
i=json.load(open('idx.json'))
for t,cap in(('l',1100),('r',1500)):
    B=[]
    for x in sorted(i,key=lambda x:-os.path.getsize(f"d/{t}{x['q']}.json")):
        z=os.path.getsize(f"d/{t}{x['q']}.json")/1024
        for b in B:
            if b[0]+z<=cap:b[0]+=z;b[1].append(x['q']);break
        else:B.append([z,[x['q']]])
    for n,(z,qs) in enumerate(B):
        json.dump({str(q):json.load(open(f'd/{t}{q}.json')) for q in qs},open(f'd/{t}c{n}.json','w'),ensure_ascii=False,separators=(',',':'))
        for x in i:
            if x['q'] in qs:x[t]=n
    print(t,len(B))
json.dump(i,open('idx.json','w'),ensure_ascii=False,separators=(',',':'))
