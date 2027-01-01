# -*- coding: utf-8 -*-
# 국가법령정보 Open API에서 현행 법령을 받아 바탕화면에 law_data.zip 하나로 저장합니다.
# 인증키는 화면에서 입력받아 호출에만 쓰고, 파일에는 남기지 않습니다.
import re, sys, time, datetime, getpass, zipfile, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

LAWS = [
 "대한민국헌법",
 "행정기본법",
 "행정절차법",
 "행정심판법",
 "행정소송법",
 "국가배상법",
 "행정대집행법",
 "민법",
 "민사소송법",
 "민사집행법",
 "형법",
 "형사소송법",
 "상법",
 "감정평가 및 감정평가사에 관한 법률",
 "공익사업을 위한 토지 등의 취득 및 보상에 관한 법률",
 "부동산 가격공시에 관한 법률",
 "국토의 계획 및 이용에 관한 법률",
 "건축법",
 "공간정보의 구축 및 관리 등에 관한 법률",
 "국유재산법",
 "도시 및 주거환경정비법",
 "부동산등기법",
 "동산ㆍ채권 등의 담보에 관한 법률",
 "근로기준법",
 "노동조합및노동관계조정법",
 "최저임금법",
 "근로자퇴직급여 보장법",
 "기간제 및 단시간근로자 보호 등에 관한 법률",
 "파견근로자 보호 등에 관한 법률",
 "산업안전보건법",
 "남녀고용평등과 일ㆍ가정 양립 지원에 관한 법률",
 "근로자참여및협력증진에관한법률",
 "노동위원회법",
 "직업안정법",
 "산업재해보상보험법",
 "고용보험법",
 "국민연금법",
 "국민건강보험법",
 "사회보장기본법",
 "고용보험 및 산업재해보상보험의 보험료징수 등에 관한 법률",
 "국세기본법",
 "국세징수법",
 "법인세법",
 "소득세법",
 "부가가치세법",
 "상속세 및 증여세법",
 "종합부동산세법",
 "개별소비세법",
 "조세특례제한법",
 "국제조세조정에 관한 법률",
 "조세범 처벌법",
 "지방세기본법",
 "지방세징수법",
 "지방세법",
 "지방세특례제한법",
 "공인회계사법",
 "주식회사 등의 외부감사에 관한 법률",
 "특허법",
 "실용신안법",
 "상표법",
 "디자인보호법",
 "저작권법",
 "관세법",
 "대외무역법",
 "외국환거래법",
 "자유무역협정의 이행을 위한 관세법의 특례에 관한 법률",
 "상업등기법",
 "공탁법",
 "가족관계의 등록 등에 관한 법률",
 "비송사건절차법",
 "행정소송규칙",
 "감정평가에 관한 규칙",
 "민사소송규칙",
 "민사집행규칙",
 "형사소송규칙",
 "부동산등기규칙",
 "상업등기규칙",
 "공탁규칙",
 "가족관계의 등록 등에 관한 규칙"
]
BASE = "https://www.law.go.kr/DRF/"
TODAY = datetime.date.today().strftime("%Y%m%d")
OUT = Path.home() / "Desktop" / "law_data"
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
    save("목록.txt", "\n".join(log))
    z = OUT.parent / "law_data.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        for p in sorted(OUT.iterdir()):
            f.write(p, p.name)
    bad = [x for x in log if not x.startswith("받음")]
    print("\n끝났습니다. 바탕화면의 law_data.zip 에 저장했습니다.")
    print("받은 파일 %d개, 문제 %d건" % (len(log) - len(bad), len(bad)))
    for x in bad[:20]:
        print("  " + x)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("멈췄습니다:", type(e).__name__, "- 인증키가 보이지 않게 캡처해서 보내주세요.")
    input("\nEnter를 누르면 닫힙니다.")
