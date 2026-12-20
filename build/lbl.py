# 호 번호가 길면('3의2.') 칸을 넓혀 한 줄로
def run(s):
    j=s.rindex('</style>');s=s[:j]+"""
.l{grid-template-columns:minmax(26px,max-content) 1fr!important}.l>span{white-space:nowrap;padding-right:6px}
"""+s[j:]
    return s
