def run(s):
    a="${d?(d=='o'?'맞음':'틀림'):''}</span>"
    n=s.count(a);assert n==2,n
    s=s.replace(a,"${d?`<i class=\"okm ${d=='o'?'o':'x'}\" aria-label=\"${d=='o'?'외움':'틀림'}\"></i>`:''}</span>")
    css=".okm{display:inline-block;width:16px;height:16px;flex:none;vertical-align:middle;margin-left:auto;background:var(--r1);-webkit-mask:var(--circ) center/contain no-repeat;mask:var(--circ) center/contain no-repeat}.okm.x{-webkit-mask-image:var(--slash);mask-image:var(--slash)}"
    i=s.rindex('</style>');s=s[:i]+css+s[i:]
    return s
