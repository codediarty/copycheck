# 카피클린 대표 그림 4판(14:45 대표: 한글 '카피클린' 더 크게, 아래 설명 줄 빼기, 글꼴 개선)
import asyncio, os, sys
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else 'copyclean-og-1200x630.png'
JAL='file:///home/claude/fontwork/node_modules/@noonnu/yg-jalnan/fonts/yg-jalnan-normal.woff'
WM=open('/home/claude/codediarty/copycheck_ro/_src/skkc/brand/copyclean-wordmark.inline.svg',encoding='utf-8').read().replace('#373c3e','#ffffff').replace('#0b7a4b','#6ee7b7')
BG="radial-gradient(560px 380px at 50% 50%,rgba(52,211,153,.16),rgba(52,211,153,0) 72%),radial-gradient(620px 420px at 88% 0%,rgba(110,231,183,.26),rgba(110,231,183,0) 70%),radial-gradient(520px 360px at 8% 100%,rgba(16,163,102,.32),rgba(16,163,102,0) 70%),linear-gradient(140deg,#0e6b45 0%,#0a4d33 55%,#083a27 100%)"
HTML=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'J';src:url('{JAL}') format('woff');}}
*{{margin:0;padding:0;box-sizing:border-box}}
.og{{position:relative;width:1200px;height:630px;overflow:hidden;display:flex;align-items:center;justify-content:center;background:{BG}}}
.ring{{position:absolute;border-radius:50%;border:1.5px solid rgba(255,255,255,.11)}}
.c{{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center}}
.wm{{width:540px;filter:drop-shadow(0 8px 22px rgba(0,0,0,.18))}} .wm svg{{width:100%;height:auto;display:block}}
h1{{margin-top:30px;font-family:'J',sans-serif;font-weight:400;line-height:1;letter-spacing:-0.01em;color:#fff;white-space:nowrap;text-shadow:0 10px 28px rgba(0,0,0,.20)}}
h1 em{{font-style:normal;color:#6ee7b7}}
</style></head><body><div class="og"><span class="ring" style="width:760px;height:760px;right:-300px;top:-330px"></span><span class="ring" style="width:520px;height:520px;left:-220px;bottom:-300px"></span>
<div class="c"><div class="wm" id="wm">{WM}</div><h1 id="t">카피<em>클린</em></h1></div></div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1200,'height':630})
        open('/home/claude/scratch/ogkc2/final.html','w',encoding='utf-8').write(HTML)
        await pg.goto('file:///home/claude/scratch/ogkc2/final.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        ok=await pg.evaluate("document.fonts.check(\"100px J\", '카피클린')")
        # 한글 글줄 너비를 로고 너비(540px)에 맞춤
        size=await pg.evaluate("""(()=>{const t=document.getElementById('t');t.style.fontSize='100px';const w=t.getBoundingClientRect().width;const s=Math.round(100*540/w);t.style.fontSize=s+'px';return s;})()""")
        await pg.wait_for_timeout(300)
        r=await pg.evaluate("(()=>{const a=document.getElementById('wm').getBoundingClientRect(),b=document.getElementById('t').getBoundingClientRect();return [Math.round(a.left),Math.round(a.top),Math.round(a.width),Math.round(a.height),Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)]})()")
        await pg.screenshot(path=OUT); await b.close()
        print('font ok',ok,'size',size,'boxes',r)
asyncio.run(main())
