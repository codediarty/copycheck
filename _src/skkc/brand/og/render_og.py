# 카피클린 공유 · 검색 대표 그림 후보 3개 (1200x630). 네이버는 가운데 정사각형을 잘라 보여 주므로 로고 · 이름은 가운데 560px 안에
import asyncio, os
from playwright.async_api import async_playwright
OUT='/home/claude/scratch/ogkc'
FONT="file:///home/claude/ccwork/node_modules/pretendard/dist/web/variable/woff2/PretendardVariable.woff2"
WM=open('/home/claude/codediarty/copycheck_ro/_src/skkc/brand/copyclean-wordmark.inline.svg',encoding='utf-8').read()
WM_W=WM.replace('#373c3e','#ffffff').replace('#0b7a4b','#6ee7b7')
DOC='<svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="m9 15 2 2 4-4"/></svg>'
BASE="""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'P';font-weight:45 920;src:url('%s') format('woff2-variations');}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'P',sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-0.025em;word-break:keep-all}
.og{position:relative;width:1200px;height:630px;overflow:hidden;display:flex;align-items:center;justify-content:center}
.c{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center;text-align:center}
.lg{display:flex;align-items:center;justify-content:center;border-radius:36px}
.lg svg{fill:none;stroke-linecap:round;stroke-linejoin:round}
.ring{position:absolute;border-radius:50%%;border:1.5px solid rgba(255,255,255,.12)}
.ft{position:absolute;left:0;right:0;bottom:34px;z-index:2;text-align:center;font-size:22px;font-weight:700;letter-spacing:.02em}
%s
</style></head><body>%s</body></html>"""
GREEN_BG="background:radial-gradient(620px 420px at 88% 0%,rgba(110,231,183,.30),rgba(110,231,183,0) 70%),radial-gradient(520px 360px at 8% 100%,rgba(16,163,102,.35),rgba(16,163,102,0) 70%),linear-gradient(140deg,#0e6b45 0%,#0a4d33 55%,#083a27 100%);"
A=("""
.a{%s}
.a .lg{width:136px;height:136px;background:#fff;box-shadow:0 24px 50px -18px rgba(0,0,0,.45)}
.a .lg svg{width:74px;height:74px;stroke:#0b7a4b;stroke-width:2.1}
.a h1{margin-top:30px;font-size:124px;font-weight:860;color:#fff;letter-spacing:-0.045em;line-height:1}
.a p{margin-top:26px;font-size:33px;font-weight:700;color:#bbf7d0;letter-spacing:-0.02em}
.a .ft{color:rgba(236,253,245,.62)}
""" % GREEN_BG, """<div class="og a"><span class="ring" style="width:760px;height:760px;right:-300px;top:-330px"></span><span class="ring" style="width:520px;height:520px;left:-220px;bottom:-300px"></span>
<div class="c"><span class="lg">%s</span><h1>카피클린</h1><p>무료 AI 작성률 검사 · AI 작성률 낮추기</p></div><div class="ft">skkc.co.kr · 성균관컨설팅</div></div>""" % DOC)
B=("""
.b{background:radial-gradient(640px 420px at 90% 0%,rgba(16,163,102,.16),rgba(16,163,102,0) 70%),radial-gradient(560px 380px at 6% 100%,rgba(16,163,102,.10),rgba(16,163,102,0) 70%),linear-gradient(180deg,#f7faf9,#ffffff)}
.b .lg{width:136px;height:136px;background:linear-gradient(135deg,#12a86a,#0b7a4b);box-shadow:0 26px 50px -20px rgba(11,122,75,.55)}
.b .lg svg{width:74px;height:74px;stroke:#fff;stroke-width:2.1}
.b h1{margin-top:30px;font-size:124px;font-weight:860;color:#0f172a;letter-spacing:-0.045em;line-height:1}
.b p{margin-top:26px;font-size:33px;font-weight:700;color:#0b7a4b}
.b .ring{border-color:rgba(11,122,75,.10)}
.b .ft{color:#64748b}
""", """<div class="og b"><span class="ring" style="width:760px;height:760px;right:-300px;top:-330px"></span><span class="ring" style="width:520px;height:520px;left:-220px;bottom:-300px"></span>
<div class="c"><span class="lg">%s</span><h1>카피클린</h1><p>무료 AI 작성률 검사 · AI 작성률 낮추기</p></div><div class="ft">skkc.co.kr · 성균관컨설팅</div></div>""" % DOC)
C=("""
.cc{%s}
.cc .wm{width:560px}
.cc .wm svg{width:100%%;height:auto;display:block}
.cc h1{margin-top:34px;font-size:62px;font-weight:820;color:#fff;letter-spacing:-0.03em;line-height:1}
.cc p{margin-top:22px;font-size:31px;font-weight:700;color:#bbf7d0}
.cc .ft{color:rgba(236,253,245,.62)}
""" % GREEN_BG, """<div class="og cc"><span class="ring" style="width:760px;height:760px;right:-300px;top:-330px"></span><span class="ring" style="width:520px;height:520px;left:-220px;bottom:-300px"></span>
<div class="c"><div class="wm">%s</div><h1>카피클린</h1><p>무료 AI 작성률 검사 · AI 작성률 낮추기</p></div><div class="ft">skkc.co.kr · 성균관컨설팅</div></div>""" % WM_W)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1200,'height':630})
        for name,(css,html) in [('A',A),('B',B),('C',C)]:
            await pg.set_content(BASE%(FONT,css,html)); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/og_{name}.png')
        await b.close()
asyncio.run(main())
print('ok')
