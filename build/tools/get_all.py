# GitHub Actions용: 법제처에서 현행 법령을 받아 $LAW_API/law_data.zip, law_data2.zip 만들기 (인증키는 환경변수 OC)
import os, re, sys, zipfile, importlib.util
import xml.etree.ElementTree as ET
from pathlib import Path
H = Path(__file__).resolve().parent.parent
def mod(n):
    sp = importlib.util.spec_from_file_location(n, H / (n + '.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
g1, g2 = mod('get_laws'), mod('get_laws2')
key = os.environ.get('OC', '').strip()
if not key: sys.exit('OC 비밀값이 없어요')
API = Path(os.environ.get('LAW_API', '/tmp/api')); API.mkdir(parents=True, exist_ok=True)
nz = g1.nz; bad = []
def law(g, names, out, log):
    def save(fn, t): (out / fn).write_text(t.replace(key, ''), encoding='utf-8')
    for name in names:
        try:
            got = g.find(name, key)
            if '' not in got: bad.append('못 찾음 ' + name)
            for kind, (nm, mst, ef, lid) in got.items():
                fn = '%s_%s_%s.xml' % (nz(nm), ef, mst)
                save(fn, g.call('lawService.do', key, target='eflaw', MST=mst, efYd=ef)); log.append('\t'.join(['받음', nm, ef, mst, lid]))
            if '' in got and any(k for k in got):
                save(nz(name) + '_위임.xml', g.call('lawService.do', key, target='lsDelegated', MST=got[''][1]))
            print(name, len(got), flush=True)
        except Exception as e:
            bad.append('오류 %s %s' % (name, str(e).replace(key, '***')))
    return save
def pack(out, zn):
    with zipfile.ZipFile(API / zn, 'w', zipfile.ZIP_DEFLATED) as f:
        for p in sorted(out.iterdir()): f.write(p, p.name)
o1 = API / 'law_data'; o1.mkdir(exist_ok=True); l1 = []
s1 = law(g1, g1.LAWS, o1, l1); s1('목록.txt', '\n'.join(l1)); pack(o1, 'law_data.zip')
o2 = API / 'law_data2'; o2.mkdir(exist_ok=True); l2 = []
s2 = law(g2, g2.LAWS, o2, l2)
for name in g2.RULES:
    try:
        t = g2.call('lawSearch.do', key, target='admrul', query=name, display='100'); s2('행정규칙검색_%s.xml' % nz(name), t); best = None
        for e in ET.fromstring(t.encode('utf-8')).iter('admrul'):
            d = {c.tag: (c.text or '').strip() for c in e}; sid, ef = d.get('행정규칙일련번호', ''), d.get('시행일자', '')
            if nz(d.get('행정규칙명')) == nz(name) and sid and ef <= g2.TODAY and (not best or ef > best[1]): best = (sid, ef)
        if not best: bad.append('못 찾음 ' + name); continue
        s2('행정규칙_%s_%s_%s.xml' % (nz(name), best[1], best[0]), g2.call('lawService.do', key, target='admrul', ID=best[0])); l2.append('받음\t' + name)
    except Exception as e:
        bad.append('오류 %s %s' % (name, str(e).replace(key, '***')))
s2('목록.txt', '\n'.join(l2)); pack(o2, 'law_data2.zip')
print('문제', len(bad)); [print(' ', x) for x in bad]
if bad: sys.exit(1)
