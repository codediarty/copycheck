# -*- coding: utf-8 -*-
"""2026.12.03 19:14 대표: '카피체크 뭔가 좀 저화질인데 고화질로 개선하면서 멘트도 수정' + 문구 전 · 후 표
카피체크 상품(아임웹 254) 대표 그림만 새로 그림. 예전 render_auto.py(750px, 1배, set_content 라 file:// 글꼴이 안 불러와질 수 있음)는 그대로 둠.
  - 2배 해상도(1500x1500 PNG), HTML 을 파일로 저장한 뒤 goto(file://) 로 열고 document.fonts.check 로 Pretendard 적용 확인
  - 문구는 대표 표 그대로(브랜드 부제 · 상단 제목 · 강조 문구 셋 · 큰 글씨 두 줄 · 오른쪽 아래 · 아래 제목 · 아래 설명 둘)
python3 render_auto_hd.py  ->  auto/cc-auto-hd.png
"""
import asyncio, base64, os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "auto")
FONT = "file:///home/claude/ccwork/node_modules/pretendard/dist/web/variable/woff2/PretendardVariable.woff2"
GH = "/home/claude/codediarty"


def data_uri(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


B = dict(
    head='<img class="im" src="%s" alt="CopyCheck"><div class="br"><small>카피체크 · AI 작성률 검사 및 개선</small></div>' % data_uri(GH + "/copycheck_ro/docs/assets/img/cc-logo.png"),
    dom="copycheck.skkc.co.kr", acc="#066b4b", chk="#07875e", glow="110,231,183", g1="#0b7a55", g2="#066b4b", g3="#044a34", shadow="4,74,52",
    chip="#ecfdf5", soft="236,253,245", strong="#d1fae5",
    t1="AI 작성률 정밀 개선", p1="문서 전체 정밀 개선", p2="원문의 핵심 내용 유지", p3="기존 파일 형식 유지",
    m1="AI 작성률 낮추기", m2="원문의 의미는 그대로", fmt="한글 · 워드 · PDF · 텍스트", br_="평균 5분 만에 개선 문서 발송",
    ti="AI 작성률 정밀 개선", c1t="기존 파일 형식 그대로 개선 문서 제공", c2t="개선 전후 AI 작성률 감소 효과 확인",
)

CHECK = '<i><svg viewBox="0 0 24 24"><path d="m5 12 5 5L20 7"/></svg></i>'

HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'P';font-weight:45 920;src:url('%(font)s') format('woff2-variations');}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:750px;height:750px;background:#fff}
body{font-family:'P',sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-0.02em;color:#0f172a;word-break:keep-all}
.c{width:750px;height:750px;background:#fff;padding:46px 48px 44px;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:12px;height:56px}
.im{height:40px;width:auto;display:block}
.br small{display:block;border-left:1px solid #e2e8f0;padding:4px 0 4px 12px;letter-spacing:.02em;font-size:13.5px;font-weight:700;color:#64748b}
.dm{margin-left:auto;font-size:17px;font-weight:700;color:%(acc)s}
.pn{position:relative;overflow:hidden;margin-top:30px;height:330px;border-radius:30px;padding:30px 34px;color:#fff;
 background:radial-gradient(420px 260px at 100%% 0%%,rgba(%(glow)s,.28),rgba(%(glow)s,0) 70%%),linear-gradient(140deg,%(g1)s 0%%,%(g2)s 55%%,%(g3)s 100%%);
 box-shadow:0 30px 60px -30px rgba(%(shadow)s,.7)}
.pn:after{content:"";position:absolute;right:-90px;bottom:-120px;width:330px;height:330px;border-radius:50%%;border:1px solid rgba(255,255,255,.14)}
.t1{display:flex;align-items:center;gap:10px;font-size:20px;font-weight:800}
.t1 i{display:flex;width:30px;height:30px;border-radius:9px;background:rgba(255,255,255,.16);align-items:center;justify-content:center}
.t1 svg{width:17px;height:17px;stroke:#fff;stroke-width:2.4;fill:none;stroke-linecap:round;stroke-linejoin:round}
.pl{display:flex;gap:8px;margin-top:14px}
.pl span{padding:6px 13px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.22);font-size:14.5px;font-weight:700;color:%(chip)s}
.big2{margin-top:22px}
.big2 b{display:block;font-size:54px;font-weight:850;letter-spacing:-0.045em;line-height:1.14}
.ft{position:absolute;left:34px;right:34px;bottom:28px;display:flex;align-items:flex-end;justify-content:space-between;gap:16px}
.ft small{font-size:15px;font-weight:700;color:rgba(%(soft)s,.78)}
.ft strong{font-size:21px;font-weight:800;letter-spacing:-0.02em;color:%(strong)s}
.ti{margin-top:34px;font-size:33px;font-weight:850;letter-spacing:-0.035em}
.ck{margin-top:16px;display:flex;flex-direction:column;gap:11px}
.ck p{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:600;color:#334155}
.ck i{display:flex;width:24px;height:24px;border-radius:50%%;background:%(chk)s;align-items:center;justify-content:center;flex-shrink:0}
.ck svg{width:14px;height:14px;stroke:#fff;stroke-width:3.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
</style></head><body><div class="c">
<div class="hd">%(head)s<span class="dm">%(dom)s</span></div>
<div class="pn">
 <div class="t1"><i><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg></i>%(t1)s</div>
 <div class="pl"><span>%(p1)s</span><span>%(p2)s</span><span>%(p3)s</span></div>
 <div class="big2"><b>%(m1)s</b><b>%(m2)s</b></div>
 <div class="ft"><small>%(fmt)s</small><strong>%(br_)s</strong></div>
</div>
<p class="ti">%(ti)s</p>
<div class="ck"><p>%(ck)s%(c1t)s</p><p>%(ck)s%(c2t)s</p></div>
</div></body></html>"""


async def main():
    os.makedirs(OUT, exist_ok=True)
    html = HTML % dict(B, font=FONT, ck=CHECK)
    tmp = "/tmp/cc_auto_hd.html"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html)
    async with async_playwright() as p:
        br = await p.chromium.launch()
        pg = await br.new_page(viewport={"width": 750, "height": 750}, device_scale_factor=2)
        await pg.goto("file://" + tmp)
        await pg.evaluate("document.fonts.ready")
        ok = await pg.evaluate("document.fonts.check('800 20px P')")
        over = await pg.evaluate("""() => [...document.querySelectorAll('.pl, .ft, .big2 b, .ck p, .hd')].map(e => e.scrollWidth > e.clientWidth + 1 ? e.className || e.tagName : '').filter(Boolean)""")
        pills = await pg.evaluate("""() => { const pl = document.querySelector('.pl').getBoundingClientRect(), pn = document.querySelector('.pn').getBoundingClientRect(); return [Math.round(pl.right), Math.round(pn.right - 34)]; }""")
        await pg.screenshot(path=os.path.join(OUT, "cc-auto-hd.png"), type="png")
        await br.close()
    print("font", ok, "overflow", over, "pills right / inner right", pills)


asyncio.run(main())
