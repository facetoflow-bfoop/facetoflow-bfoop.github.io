# -*- coding: utf-8 -*-
# 국가법령정보 Open API에서 현행 법령을 받아 바탕화면에 law_data2.zip 하나로 저장합니다.
# 인증키는 화면에서 입력받아 호출에만 쓰고, 파일에는 남기지 않습니다.
import re, sys, time, datetime, getpass, zipfile, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

LAWS = [
 "임금채권보장법",
 "근로복지기본법",
 "외국인근로자의 고용 등에 관한 법률",
 "공무원의 노동조합 설립 및 운영 등에 관한 법률",
 "교원의 노동조합 설립 및 운영 등에 관한 법률",
 "주세법",
 "수출용 원재료에 대한 관세 등 환급에 관한 특례법",
 "국가회계기준에 관한 규칙",
 "지방자치단체 회계기준에 관한 규칙",
 "헌법재판소법",
 "어음법",
 "수표법",
 "주택임대차보호법",
 "상가건물 임대차보호법",
 "집합건물의 소유 및 관리에 관한 법률",
 "가등기담보 등에 관한 법률",
 "부동산 실권리자명의 등기에 관한 법률"
]
RULES = ["감정평가 실무기준"]
BASE = "https://www.law.go.kr/DRF/"
TODAY = datetime.date.today().strftime("%Y%m%d")
OUT = Path.home() / "Desktop" / "law_data2"
nz = lambda s: re.sub(r"[\sㆍ·]", "", s or "")


def call(page, key, **p):
    url = BASE + page + "?" + urllib.parse.urlencode({"OC": key, "type": "XML", **p})
    for n in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                t = r.read().decode("utf-8", "replace")
            time.sleep(1)
            return t
        except Exception as e:
            err = type(e).__name__
            time.sleep(10 * (n + 1))
    raise RuntimeError("연결 실패 " + err)


def rows(text):
    root = ET.fromstring(text.encode("utf-8"))
    out = []
    for e in root.iter("law"):
        d = {c.tag: (c.text or "").strip() for c in e}
        out.append((d.get("법령명한글", ""), d.get("법령일련번호", ""), d.get("시행일자", ""), d.get("법령ID", "")))
    return out


def find(name, key):
    best = {}
    for extra in ({"nw": "3"}, {}):
        t = call("lawSearch.do", key, target="eflaw", query=name, display="100", **extra)
        for nm, mst, ef, lid in rows(t):
            kind = nz(nm)[len(nz(name)):] if nz(nm).startswith(nz(name)) else None
            if kind in ("", "시행령", "시행규칙") and mst and ef and ef <= TODAY:
                if kind not in best or ef > best[kind][2]:
                    best[kind] = (nm, mst, ef, lid)
        if "" in best:
            break
    return best


def main():
    print("법제처에 신청할 때 정한 인증키(OC)를 입력하고 Enter를 누르세요.")
    print("입력해도 화면에는 안 보이는 게 정상입니다.")
    key = getpass.getpass("인증키: ").strip()
    if not key:
        print("인증키가 비어 있습니다.")
        return
    t = call("lawSearch.do", key, target="eflaw", query="행정소송법", display="5")
    try:
        ok = bool(rows(t))
    except ET.ParseError:
        ok = False
    if not ok:
        print("\n인증에 실패했습니다. 아래 안내를 캡처해서 보내주세요.\n")
        print(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).replace(key, "***")[:400])
        return
    OUT.mkdir(parents=True, exist_ok=True)
    log = []

    def save(fn, text):
        (OUT / fn).write_text(text.replace(key, ""), encoding="utf-8")

    for i, name in enumerate(LAWS, 1):
        try:
            got = find(name, key)
            if "" not in got:
                log.append("못 찾음\t" + name)
            for kind, (nm, mst, ef, lid) in got.items():
                fn = "%s_%s_%s.xml" % (nz(nm), ef, mst)
                if not (OUT / fn).exists():
                    save(fn, call("lawService.do", key, target="eflaw", MST=mst, efYd=ef))
                log.append("\t".join(["받음", nm, ef, mst, lid]))
            if "" in got and any(k for k in got):
                fn = nz(name) + "_위임.xml"
                if not (OUT / fn).exists():
                    try:
                        save(fn, call("lawService.do", key, target="lsDelegated", MST=got[""][1]))
                    except Exception as e:
                        log.append("위임 실패\t" + name)
            print("%d/%d %s: %d개" % (i, len(LAWS), name, len(got)))
        except Exception as e:
            log.append("오류\t%s\t%s" % (name, str(e).replace(key, "***")))
            print("%d/%d %s: 실패, 넘어갑니다" % (i, len(LAWS), name))
    for name in RULES:
        try:
            t = call("lawSearch.do", key, target="admrul", query=name, display="100")
            save("행정규칙검색_%s.xml" % nz(name), t)
            best = None
            for e in ET.fromstring(t.encode("utf-8")).iter("admrul"):
                d = {c.tag: (c.text or "").strip() for c in e}
                sid, ef = d.get("행정규칙일련번호", ""), d.get("시행일자", "")
                if nz(d.get("행정규칙명")) == nz(name) and sid and ef <= TODAY and (not best or ef > best[1]):
                    best = (sid, ef)
            if not best:
                log.append("못 찾음\t" + name)
                print("%s: 못 찾음" % name)
                continue
            save("행정규칙_%s_%s_%s.xml" % (nz(name), best[1], best[0]), call("lawService.do", key, target="admrul", ID=best[0]))
            log.append("\t".join(["받음", name, best[1], best[0], "행정규칙"]))
            print("%s: 1개" % name)
        except Exception as e:
            log.append("오류\t%s\t%s" % (name, str(e).replace(key, "***")))
            print("%s: 실패, 넘어갑니다" % name)
    save("목록.txt", "\n".join(log))
    z = OUT.parent / "law_data2.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        for p in sorted(OUT.iterdir()):
            f.write(p, p.name)
    bad = [x for x in log if not x.startswith("받음")]
    print("\n끝났습니다. 바탕화면의 law_data2.zip 에 저장했습니다.")
    print("받은 파일 %d개, 문제 %d건" % (len(log) - len(bad), len(bad)))
    for x in bad[:20]:
        print("  " + x)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("멈췄습니다:", type(e).__name__, "- 인증키가 보이지 않게 캡처해서 보내주세요.")
    input("\nEnter를 누르면 닫힙니다.")
