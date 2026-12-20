# 예전 d/ 와 새 d/ 비교: 바뀐 조문 목록(changes/YYYY-MM.md), 법이 빠지거나 크게 줄면 실패
import json, os, sys, re, datetime
old, new, out = sys.argv[1], sys.argv[2], sys.argv[3]
def load(d):
    idx = json.load(open(os.path.join(d, '..', 'idx.json'))) if os.path.exists(os.path.join(d, '..', 'idx.json')) else None
    L = {}
    for f in os.listdir(d):
        if not re.match(r'lc\d+\.json$', f): continue
        for q, j in json.load(open(os.path.join(d, f))).items():
            L[j['n']] = (j.get('ef', ''), {a['i']: (a['t'], [b['x'] for b in a['b']]) for a in j['a']})
    return L
A, B = load(old), load(new)
miss = [n for n in A if n not in B]
small = [n for n in A if n in B and len(B[n][1]) < len(A[n][1]) * 0.8]
rep = []; n = 0
for nm in sorted(B):
    if nm not in A: rep.append(f'## {nm} (새로 추가)'); continue
    ea, aa = A[nm]; eb, bb = B[nm]
    ch = [i for i in sorted(set(aa) | set(bb)) if aa.get(i) != bb.get(i)]
    if not ch: continue
    n += len(ch)
    lab = lambda i: f'제{i%10000}조' + (f'의{i//10000}' if i >= 10000 else '')
    rep.append(f'## {nm} (시행 {ea} → {eb}, {len(ch)}개 조문)')
    rep += [f'- {lab(i)} ' + ('새 조문' if i not in aa else '삭제' if i not in bb else (bb[i][0])) for i in ch]
os.makedirs(os.path.dirname(out), exist_ok=True)
hd = f'# {datetime.date.today():%Y-%m} 법령 업데이트\n\n바뀐 조문 {n}개. 요약본이 있는 법은 해당 조문 요약을 다시 봐야 해요.\n'
if miss or small: hd += f'\n**중단:** 빠진 법 {miss}, 크게 줄어든 법 {small}\n'
open(out, 'w').write(hd + '\n' + '\n'.join(rep) + '\n')
print(hd); print('\n'.join(rep[:60]))
open(os.environ.get('GITHUB_OUTPUT', '/dev/null'), 'a').write(f'changed={n}\n')
sys.exit(2 if (miss or small) else 0)
