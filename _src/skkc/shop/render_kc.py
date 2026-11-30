# -*- coding: utf-8 -*-
"""2026.11.30 카피클린 AI 작성률 자동 개선(문서 1건, 글자 수로 값이 정해지는 상품 6개) 그림 만들기
  python3 render_kc.py  ->  kc-1.jpg ~ kc-6.jpg (750x750 대표 그림, 값은 그림에 넣지 않음), kc-guide.png (1200x800 디지털 파일 '이용 안내')
render.py 의 그림 틀(카피클린 초록)을 그대로 씀"""
import asyncio, os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ns = {"__file__": os.path.join(HERE, "render.py")}
src = open(os.path.join(HERE, "render.py"), encoding="utf-8").read()
exec(src[:src.index("def thumb_html")], ns)
CSS, LOGO, CHECK = ns["CSS"], ns["LOGO"], ns["CHECK"]

TIERS = [(1, "4", "천 자", "약 3쪽"), (2, "1", "만 자", "약 8쪽"), (3, "2.5", "만 자", "약 20쪽"), (4, "5", "만 자", "약 40쪽"), (5, "10", "만 자", "약 80쪽"), (6, "20", "만 자", "약 160쪽")]

def thumb_html(big, unit, pages):
    return """<!doctype html><html><head><meta charset="utf-8"><style>%s
.c{width:750px;height:750px;background:#fff;padding:46px 48px 44px;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:12px}
.lg{width:46px;height:46px;border-radius:13px;background:linear-gradient(135deg,#12a86a,#0b7a4b);display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px rgba(16,163,102,.3)}
.lg svg{width:25px;height:25px;stroke:#fff;stroke-width:2.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
.br b{display:block;font-size:27px;font-weight:800;line-height:1}
.br small{display:block;margin-top:4px;font-size:11.5px;font-weight:800;letter-spacing:.22em;color:#64748b}
.dm{margin-left:auto;font-size:17px;font-weight:700;color:#0b7a4b}
.pn{position:relative;overflow:hidden;margin-top:30px;height:330px;border-radius:30px;padding:30px 34px;color:#fff;
 background:radial-gradient(420px 260px at 100%% 0%%,rgba(110,231,183,.28),rgba(110,231,183,0) 70%%),linear-gradient(140deg,#0e6b45 0%%,#0a4d33 55%%,#083a27 100%%);
 box-shadow:0 30px 60px -30px rgba(8,58,39,.7)}
.pn:after{content:"";position:absolute;right:-90px;bottom:-120px;width:330px;height:330px;border-radius:50%%;border:1px solid rgba(255,255,255,.14)}
.t1{display:flex;align-items:center;gap:10px;font-size:20px;font-weight:800}
.t1 i{display:flex;width:30px;height:30px;border-radius:9px;background:rgba(255,255,255,.16);align-items:center;justify-content:center}
.t1 svg{width:17px;height:17px;stroke:#fff;stroke-width:2.4;fill:none;stroke-linecap:round;stroke-linejoin:round}
.pl{display:flex;gap:8px;margin-top:14px}
.pl span{padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.22);font-size:14.5px;font-weight:700;color:#ecfdf5}
.big{margin-top:22px;display:flex;align-items:baseline;gap:10px}
.big b{font-size:112px;font-weight:850;letter-spacing:-0.05em;line-height:.95}
.big span{font-size:38px;font-weight:800}
.big em{font-style:normal;font-size:24px;font-weight:700;color:rgba(236,253,245,.8)}
.ft{position:absolute;left:34px;right:34px;bottom:28px;display:flex;align-items:flex-end;justify-content:space-between}
.ft small{font-size:15px;font-weight:700;color:rgba(236,253,245,.75)}
.ft strong{font-size:22px;font-weight:800;letter-spacing:-0.02em;color:#d1fae5}
.ti{margin-top:34px;font-size:33px;font-weight:850;letter-spacing:-0.035em}
.ck{margin-top:16px;display:flex;flex-direction:column;gap:10px}
.ck p{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:600;color:#334155}
.ck i{display:flex;width:24px;height:24px;border-radius:50%%;background:#10a366;align-items:center;justify-content:center;flex-shrink:0}
.ck svg{width:14px;height:14px;stroke:#fff;stroke-width:3.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
</style></head><body><div class="c">
<div class="hd">%s<div class="br"><b>카피클린</b><small>AI DETECTOR</small></div><span class="dm">skkc.co.kr</span></div>
<div class="pn">
 <div class="t1"><i><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg></i>AI 작성률 자동 개선</div>
 <div class="pl"><span>문서 1건</span><span>결제 후 바로 시작</span><span>같은 형식 파일</span></div>
 <div class="big"><b>%s</b><span>%s</span><em>까지</em></div>
 <div class="ft"><small>A4 %s 분량까지</small><strong>한 번 더 낮추기 1회 포함</strong></div>
</div>
<p class="ti">AI 작성률 자동 개선 · %s%s까지</p>
<div class="ck"><p>%s올린 것과 같은 형식의 파일을 화면과 메일로 받아요</p><p>%s개선 전후 AI 작성률을 함께 알려 드려요</p></div>
</div></body></html>""" % (CSS, LOGO, big, unit, pages, big, unit if unit.startswith("만") else unit, CHECK, CHECK)

GUIDE = """<!doctype html><html><head><meta charset="utf-8"><style>%s
.g{width:1200px;height:800px;padding:64px 72px 56px;display:flex;flex-direction:column;background:radial-gradient(700px 420px at 90%% 0%%,rgba(16,163,102,.10),rgba(16,163,102,0) 70%%),linear-gradient(180deg,#f5f7fa,#ffffff)}
.hd{display:flex;align-items:center;gap:14px}
.lg{width:52px;height:52px;border-radius:15px;background:linear-gradient(135deg,#12a86a,#0b7a4b);display:flex;align-items:center;justify-content:center}
.lg svg{width:28px;height:28px;stroke:#fff;stroke-width:2.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
.br b{display:block;font-size:30px;font-weight:800;line-height:1}
.br small{display:block;margin-top:5px;font-size:12px;font-weight:800;letter-spacing:.22em;color:#64748b}
.op{margin-left:auto;font-size:18px;font-weight:700;color:#64748b}
h1{margin-top:62px;font-size:54px;font-weight:850;letter-spacing:-0.04em}
h1 em{font-style:normal;color:#0b7a4b}
.sub{margin-top:14px;font-size:22px;line-height:1.6;color:#475569}
.st{margin-top:44px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.s{padding:30px 26px 32px;border-radius:22px;background:#fff;border:1px solid #e2e8f0;box-shadow:0 18px 40px -30px rgba(15,23,42,.35)}
.s em{display:block;font-style:normal;font-size:14px;font-weight:800;letter-spacing:.08em;color:#10a366}
.s b{display:block;margin-top:14px;font-size:25px;font-weight:800;letter-spacing:-0.03em}
.s p{margin-top:10px;font-size:17px;line-height:1.6;color:#475569}
.ft{margin-top:auto;padding-top:22px;border-top:1px solid #e2e8f0;display:flex;justify-content:space-between;font-size:16px;color:#64748b;font-weight:600}
</style></head><body><div class="g">
<div class="hd">%s<div class="br"><b>카피클린</b><small>AI DETECTOR</small></div><span class="op">운영 성균관컨설팅</span></div>
<h1>AI 작성률 자동 개선 <em>이용 안내</em></h1>
<p class="sub">결제가 끝나면 결제한 창에서 문서 개선이 바로 시작돼요.<br>창을 닫았다면 결제 확인 메일의 <b>개선된 문서 받기</b> 단추를 눌러 주세요.</p>
<div class="st">
 <div class="s"><em>STEP 01</em><b>결제 완료</b><p>결제가 확인되면 메일로도 이어서 받는 단추를 보내 드려요.</p></div>
 <div class="s"><em>STEP 02</em><b>자동 개선</b><p>검사한 문서의 AI 패턴 문장을 엔진이 바로 다듬어요. 보통 1~3분.</p></div>
 <div class="s"><em>STEP 03</em><b>파일 받기</b><p>올린 것과 같은 형식의 파일을 화면에서 내려받고 메일로도 받아요.</p></div>
 <div class="s"><em>STEP 04</em><b>한 번 더</b><p>더 낮추고 싶다면 한 번 더 낮추기를 눌러요. 1회가 들어 있어요.</p></div>
</div>
<div class="ft"><span>문의 skcdesk.channel.io</span><span>성균관컨설팅 · skkc.co.kr</span></div>
</div></body></html>""" % (CSS, LOGO)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 750, "height": 750}, device_scale_factor=1)
        for n, big, unit, pages in TIERS:
            await pg.set_content(thumb_html(big, unit, pages))
            await pg.wait_for_timeout(250)
            await pg.screenshot(path=os.path.join(HERE, "kc-%d.jpg" % n), type="jpeg", quality=90)
        pg2 = await b.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=1)
        await pg2.set_content(GUIDE)
        await pg2.wait_for_timeout(300)
        await pg2.screenshot(path=os.path.join(HERE, "kc-guide.png"))
        await b.close()

asyncio.run(main())
print("ok", len(TIERS))
