import re
s=open('index.html').read()
n='<meta name="claude:search" content="전문직 수험생용 조문 암기 앱의 한국어 데모. 8개 시험 중 하나와 현행 법령과 기준 97개 중 하나를 고르고 가로 마인드맵이나 세로 목록으로 장·절 구조를 본 뒤 구조, 조문 이름, 빈칸, 백지복습 순서로 외운다. 시행령과 시행규칙이 조문 아래에 연결되고 행정소송법에는 쉬운 해설이 있다. 회색 바탕에 흰 둥근 카드와 파란 버튼, 파란 손글씨 답과 빨간 채점 표시를 한 화면이고 다크모드가 있는 법전 암기 앱, 플래시카드.">'
s,c=re.subn(r'<meta name="claude:search"[^>]*>',n,s);assert c==1;open('index.html','w').write(s)
