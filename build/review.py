import json,re,html
D=json.load(open('law.json'));P=open('page.html').read()
H='''너는 법령 검수자다. 아래 [원문]만 근거로 [검수할 문장]을 하나씩 검사하라.

규칙
- 모든 문장을 빠짐없이 검사한다. 생략하거나 묶지 않는다.
- 판정은 맞음 / 틀림 / 애매 중 하나다. 원문에서 근거 구절을 찾지 못하면 반드시 애매로 판정한다.
- 근거는 원문 구절을 글자 그대로 10~40자 인용한다. 지어내거나 바꿔 쓰지 않는다.
- 주체, 기간, 조건, 단서, "할 수 있다"와 "하여야 한다"의 차이를 특히 본다.
- 쉬운 말로 줄인 것 자체는 틀림이 아니다. 줄이면서 뜻이 달라지거나, 수험생이 잘못 외울 만큼 중요한 단서가 빠졌을 때만 틀림 또는 애매로 판정한다.
- 배경지식으로 보충하지 않는다. 설명이 맞을 것이라고 가정하지 않는다.

출력 형식: 문장마다 한 줄, 다른 말은 쓰지 않는다.
ID | 판정 | 원문 근거 인용 | 문제점 | 수정안
(맞음이면 문제점과 수정안은 - 로 쓴다. 답이 길어 끊기면 "계속"이라고 할 때 이어서 쓴다. 마지막 줄에 검사한 문장 수를 쓴다.)
'''
def org(a):
    o=[f"제{a['i']}조({a['t']})"]
    for b in a['b']:
        if not b.get('f'):o.append('  '*b['v']+(b['l']+' ' if b['l'] else '')+b['x'])
    return '\n'.join(o)
key={}
def part(no,lo,hi,story=False):
    L=[a for a in D if lo<=a['i']<=hi and a['t']!='(삭제)'];o=[H];c=0
    for a in L:
        o.append('='*30+'\n[원문]\n'+org(a)+'\n\n[검수할 문장]')
        for p,S in(('A',[a['y']]),('B',a['g']),('C',a['m'])):
            for k,t in enumerate(S,1):
                i=f"{a['i']}-{p}{k}";o.append(f'{i}: {t}');key[i]=t;c+=1
    if story:
        sec=P[P.index('<section id="v-intro"'):];sec=sec[:sec.index('</section>\n<style>') if '</section>\n<style>' in sec else sec.index('data-s0')]
        T=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip() for x in re.findall(r'<(?:p class="case"|li|dd|p style[^>]*)>(.*?)</(?:p|li|dd)>',sec,re.S)]
        o.append('='*30+'\n[소개 이야기 검수용 원문: 제9조~제34조]\n'+'\n\n'.join(org(a) for a in D if 9<=a['i']<=34)+'\n\n[검수할 문장] 근거가 앞부분 원문(제3조, 제4조, 제35조~제46조)에 있으면 그것을 인용한다.\n'+'\n\n'.join(org(a) for a in D if a['i'] in(3,4))+'\n')
        for k,t in enumerate(T,1):o.append(f'이야기-{k}: {t}');key[f'이야기-{k}']=t;c+=1
    o.append('\n'+'='*30+f'\n이 파일의 검수할 문장은 모두 {c}개다.')
    f=f'행정소송법 검수 {no}.txt';open(f,'w').write('\n'.join(o));print(f,c,len('\n'.join(o)))
part(1,1,17);part(2,18,34);part(3,35,46,True)
json.dump(key,open('key.json','w'),ensure_ascii=False)
