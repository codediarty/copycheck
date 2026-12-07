# -*- coding: utf-8 -*-
"""2026.12.07 대표 17:26 '한국휴머나이징 이거는 자동화로 전환해줘 토큰 말고 … 19000원에'
한국휴머나이징 AI 작성률 낮추기(문서 1건 19,000원) 그림 세 장. 다른 형제 그림 · 스크립트는 그대로 둠.
  - auto/hg-auto-hd.png    : 아임웹 상품 대표 그림(2배 해상도 1500x1500, 카피체크 cc-auto-hd.png 와 같은 틀)
  - auto/hg-auto-0.jpg     : 사이트 구조화 데이터(Product image)용 750x750
  - auto/hg-auto-guide.png : 디지털 파일 '이용 안내'(1200x800)
손님에게 보이는 글에 '자동'을 쓰지 않음(12.03 대표 규칙). 값은 그림에 넣지 않음.
python3 render_auto_hg.py
"""
import asyncio, base64, os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "auto")
FONT = "file:///home/claude/ccwork/node_modules/pretendard/dist/web/variable/woff2/PretendardVariable.woff2"
LOGO = "/home/claude/humanizing/docs/assets/img/logo-full.png"


def data_uri(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


B = dict(
    head='<img class="im" src="%s" alt="한국휴머나이징"><div class="br"><small>AI 윤문 · AI 작성률 낮추기</small></div>' % data_uri(LOGO),
    dom="humanizing.ai.kr", acc="#145ce0", chk="#145ce0", glow="120,170,255", g1="#1a56d6", g2="#0e3a99", g3="#082657", shadow="8,38,87",
    chip="#eaf1ff", soft="232,240,255", strong="#d6e4ff",
    t1="AI 윤문 · 문장 교정", p1="문서 전체 윤문", p2="원문의 뜻 그대로", p3="기존 파일 형식 유지",
    m1="AI 작성률 낮추기", m2="우리말답게 다듬기", fmt="한글 · 워드 · PDF · 텍스트", br_="평균 5분 만에 교정 문서 발송",
    ti="AI 작성률 낮추기 · AI 윤문", c1t="기존 파일 형식 그대로 교정 문서 제공", c2t="교정 전후 AI 작성률 함께 확인",
    op="운영 성균관컨설팅", help="문의 token@humanizing.ai.kr", name="한국휴머나이징",
)

CHECK = '<i><svg viewBox="0 0 24 24"><path d="m5 12 5 5L20 7"/></svg></i>'

CARD = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'P';font-weight:45 920;src:url('%(font)s') format('woff2-variations');}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:750px;height:750px;background:#fff}
body{font-family:'P',sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-0.02em;color:#0f172a;word-break:keep-all}
.c{width:750px;height:750px;background:#fff;padding:46px 48px 44px;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:12px;height:56px}
.im{height:36px;width:auto;display:block}
.br small{display:block;border-left:1px solid #e2e8f0;padding:4px 0 4px 12px;letter-spacing:.02em;font-size:13.5px;font-weight:700;color:#64748b}
.dm{margin-left:auto;font-size:17px;font-weight:700;color:%(acc)s}
.pn{position:relative;overflow:hidden;margin-top:30px;height:330px;border-radius:30px;padding:30px 34px;color:#fff;
 background:radial-gradient(420px 260px at 100%% 0%%,rgba(%(glow)s,.30),rgba(%(glow)s,0) 70%%),linear-gradient(140deg,%(g1)s 0%%,%(g2)s 55%%,%(g3)s 100%%);
 box-shadow:0 30px 60px -30px rgba(%(shadow)s,.7)}
.pn:after{content:"";position:absolute;right:-90px;bottom:-120px;width:330px;height:330px;border-radius:50%%;border:1px solid rgba(255,255,255,.14)}
.t1{display:flex;align-items:center;gap:10px;font-size:20px;font-weight:800}
.t1 i{display:flex;width:30px;height:30px;border-radius:9px;background:rgba(255,255,255,.16);align-items:center;justify-content:center}
.t1 svg{width:17px;height:17px;stroke:#fff;stroke-width:2.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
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
 <div class="t1"><i><svg viewBox="0 0 24 24"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg></i>%(t1)s</div>
 <div class="pl"><span>%(p1)s</span><span>%(p2)s</span><span>%(p3)s</span></div>
 <div class="big2"><b>%(m1)s</b><b>%(m2)s</b></div>
 <div class="ft"><small>%(fmt)s</small><strong>%(br_)s</strong></div>
</div>
<p class="ti">%(ti)s</p>
<div class="ck"><p>%(ck)s%(c1t)s</p><p>%(ck)s%(c2t)s</p></div>
</div></body></html>"""

GUIDE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'P';font-weight:45 920;src:url('%(font)s') format('woff2-variations');}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1200px;height:800px}
body{font-family:'P',sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-0.02em;color:#0f172a;word-break:keep-all}
.g{width:1200px;height:800px;padding:64px 72px 56px;display:flex;flex-direction:column;background:radial-gradient(700px 420px at 90%% 0%%,rgba(%(glow)s,.16),rgba(%(glow)s,0) 70%%),linear-gradient(180deg,#f5f7fb,#ffffff)}
.hd{display:flex;align-items:center;gap:14px;height:56px}
.im{height:42px;width:auto;display:block}
.br small{display:block;border-left:1px solid #e2e8f0;padding:4px 0 4px 14px;letter-spacing:.02em;font-size:14px;font-weight:700;color:#64748b}
.op{margin-left:auto;font-size:18px;font-weight:700;color:#64748b}
h1{margin-top:62px;font-size:54px;font-weight:850;letter-spacing:-0.04em}
h1 em{font-style:normal;color:%(acc)s}
.sub{margin-top:14px;font-size:22px;line-height:1.6;color:#475569}
.st{margin-top:44px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.s{padding:30px 26px 32px;border-radius:22px;background:#fff;border:1px solid #e2e8f0;box-shadow:0 18px 40px -30px rgba(15,23,42,.35)}
.s em{display:block;font-style:normal;font-size:14px;font-weight:800;letter-spacing:.08em;color:%(chk)s}
.s b{display:block;margin-top:14px;font-size:25px;font-weight:800;letter-spacing:-0.03em}
.s p{margin-top:10px;font-size:17px;line-height:1.6;color:#475569}
.ft{margin-top:auto;padding-top:22px;border-top:1px solid #e2e8f0;display:flex;justify-content:space-between;font-size:16px;color:#64748b;font-weight:600}
</style></head><body><div class="g">
<div class="hd">%(head)s<span class="op">%(op)s</span></div>
<h1>AI 작성률 낮추기 <em>이용 안내</em></h1>
<p class="sub">결제가 끝나면 결제한 창에서 문서 개선이 바로 시작돼요.<br>창을 닫았다면 결제 완료 메일의 <b>개선된 문서 받기</b> 단추를 눌러 주세요.</p>
<div class="st">
 <div class="s"><em>STEP 01</em><b>결제 완료</b><p>결제가 확인되면 메일로도 이어서 받는 단추를 보내 드려요.</p></div>
 <div class="s"><em>STEP 02</em><b>문서 개선</b><p>검사한 문서의 AI 패턴 문장을 엔진이 바로 다듬어요. 보통 5분 이내.</p></div>
 <div class="s"><em>STEP 03</em><b>파일 받기</b><p>올린 것과 같은 형식의 파일을 화면에서 내려받고 메일로도 받아요.</p></div>
 <div class="s"><em>STEP 04</em><b>확인하기</b><p>개선 전후 AI 작성률을 보고, 숫자 · 인용 · 고유명사는 원문과 대조해요.</p></div>
</div>
<div class="ft"><span>%(help)s</span><span>%(name)s · %(dom)s</span></div>
</div></body></html>"""


async def shot(br, html, w, h, scale, path, kind):
    tmp = "/tmp/hg_render_%d.html" % w
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(html)
    pg = await br.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
    await pg.goto("file://" + tmp)
    await pg.evaluate("document.fonts.ready")
    ok = await pg.evaluate("document.fonts.check('800 20px P')")
    over = await pg.evaluate("""() => [...document.querySelectorAll('.pl, .ft, .big2 b, .ck p, .hd, .st, .s')].map(e => e.scrollWidth > e.clientWidth + 1 ? (e.className || e.tagName) : '').filter(Boolean)""")
    if kind == "jpeg":
        await pg.screenshot(path=path, type="jpeg", quality=90)
    else:
        await pg.screenshot(path=path, type="png")
    await pg.close()
    return ok, over


async def main():
    os.makedirs(OUT, exist_ok=True)
    card = CARD % dict(B, font=FONT, ck=CHECK)
    guide = GUIDE % dict(B, font=FONT)
    async with async_playwright() as p:
        br = await p.chromium.launch()
        r1 = await shot(br, card, 750, 750, 2, os.path.join(OUT, "hg-auto-hd.png"), "png")
        r2 = await shot(br, card, 750, 750, 1, os.path.join(OUT, "hg-auto-0.jpg"), "jpeg")
        r3 = await shot(br, guide, 1200, 800, 1, os.path.join(OUT, "hg-auto-guide.png"), "png")
        await br.close()
    print("hd", r1, "card", r2, "guide", r3)


asyncio.run(main())
