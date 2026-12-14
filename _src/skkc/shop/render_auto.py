# -*- coding: utf-8 -*-
"""2026.12.01 AI 작성률 자동 개선 상품 그림(새 결제 카드 문구) 만들기
대표 09:41: '20만 자까지 문서 통으로 이런 결제 카드 좀 별로다' →
  AI 작성률 자동 개선 / 결제 즉시 시작 · 문서 전체 개선 · 이메일 자동 발송 / 10분 이내 개선 완료 /
  한글·워드·PDF·텍스트 / AI 패턴 제거 · 원문 의미 유지
  대표 12.01 11:44: 카드 알약 '이메일 자동 발송' → '개선 결과물 이메일로 10분 이내 발송'
  대표 12.01 12:18: 안내 시간 10분 → 5분 이내(알약 · 큰 숫자 · 이용 안내 STEP 02)
  대표 12.01 12:27: 큰 글씨와 아래 오른쪽을 서로 바꿈 → 큰 글씨 'AI 패턴 제거 / 원문 의미 유지', 아래 오른쪽 '5분 이내 개선 완료'
  python3 render_auto.py  ->  auto/kc-0.jpg(카피클린 상품 251 새 대표 그림) · auto/{hm,ah,cc}-auto-0.jpg(형제 세 곳 750x750)
                               auto/{hm,ah,cc}-auto-guide.png(디지털 파일 '이용 안내' 1200x800)
  대표 12.14 17:58: 'AI패턴 제거라고 하면 너무 문장을 삭제하는 느낌' → 큰 글씨 'AI 작성률 개선 / 원문 의미 유지'(252 · 253 그림, 형제 사이트 auto-card.jpg)
  대표 12.14 18:50 '메인들은 안 건들기로 했잖아' → 카피클린(251, 메인)은 예전 'AI 패턴 제거'로 되돌림
  대표 12.14 18:55 '카피클린은 AI 작성률 개선 > AI 작성률 낮추기 / 원문 의미 유지 > 원문 최대한 유지' → kc 만 큰 글씨 'AI 작성률 낮추기 / 원문 최대한 유지'(B kc big1 · big2)
값은 그림에 넣지 않음(상품 값만 바꾸면 되게). 예전 kc-0.jpg · render_kc1.py 는 그대로 둠"""
import asyncio, base64, os, sys
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "auto")
FONT = "file:///home/claude/ccwork/node_modules/pretendard/dist/web/variable/woff2/PretendardVariable.woff2"
GH = "/home/claude/codediarty"

def data_uri(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()

KC_LOGO = ('<span class="lg"><svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>'
           '<path d="M14 2v6h6"/><path d="m9 15 2 2 4-4"/></svg></span>')

# 브랜드마다: 머리(로고 · 이름 · 작은 글 · 주소) · 판 색 · 강조 색
B = {
    "kc": dict(file="kc-0.jpg", guide=None, head=KC_LOGO + '<div class="br"><b>카피클린</b><small>AI DETECTOR</small></div>', dom="skkc.co.kr",
               acc="#0b7a4b", chk="#10a366", glow="110,231,183", g1="#0e6b45", g2="#0a4d33", g3="#083a27", shadow="8,58,39", chip="#ecfdf5", soft="236,253,245", strong="#d1fae5",
               name="카피클린", op="운영 성균관컨설팅", help="문의 skcdesk.channel.io",
               ck1="원본 파일 형식 유지 및 이메일 발송", ck2="개선 전후 AI 작성률 결과 제공",
               big1="AI 작성률 낮추기", big2="원문 최대한 유지"),   # 12.14 18:55 대표 '카피클린은 AI 작성률 개선 > AI 작성률 낮추기 이걸로 해줘 / 원문 의미 유지 > 원문 최대한 유지'(18:50 에는 예전 'AI 패턴 제거'로 되돌렸었음)   # 2026.12.12 15:58 대표 표(카피클린 그림 아래 두 줄만, 형제는 그대로)
    "hm": dict(file="hm-auto-0.jpg", guide="hm-auto-guide.png",
               head='<img class="im" src="%s" alt=""><div class="br"><b>Humani</b><small>휴머나이 · AI 휴머나이저</small></div>' % data_uri(GH + "/humani/docs/assets/img/humani-head.png"),
               dom="humanai.io.kr", acc="#1f5bff", chk="#1f5bff", glow="147,180,255", g1="#2a5cff", g2="#1a3fd6", g3="#13289c", shadow="19,40,156", chip="#eef3ff", soft="232,239,255", strong="#dbe6ff",
               name="Humani(휴머나이)", op="운영 성균관컨설팅", help="문의 token@humanai.io.kr"),
    "ah": dict(file="ah-auto-0.jpg", guide="ah-auto-guide.png",
               head='<img class="im wide" src="%s" alt="AIHuman"><div class="br br2"><small>에이아이휴먼 · AI 휴먼</small></div>' % data_uri(GH + "/aihuman/docs/assets/img/logo.png"),
               dom="aihuman.ai.kr", acc="#1b5bf5", chk="#1b5bf5", glow="96,165,250", g1="#0a2a7a", g2="#061a52", g3="#00113a", shadow="0,17,58", chip="#e8f0ff", soft="226,236,255", strong="#cfe0ff",
               name="AIHuman(에이아이휴먼)", op="운영 성균관컨설팅", help="문의 token@aihuman.ai.kr"),
    "cc": dict(file="cc-auto-0.jpg", guide="cc-auto-guide.png",
               head='<img class="im wide" src="%s" alt="CopyCheck"><div class="br br2"><small>카피체크 · AI 판별 · 개선</small></div>' % data_uri(GH + "/copycheck_ro/docs/assets/img/cc-logo.png"),
               dom="copycheck.skkc.co.kr", acc="#066b4b", chk="#07875e", glow="110,231,183", g1="#0b7a55", g2="#066b4b", g3="#044a34", shadow="4,74,52", chip="#ecfdf5", soft="236,253,245", strong="#d1fae5",
               name="카피체크(CopyCheck)", op="운영 성균관컨설팅", help="문의 contact@skkc.co.kr"),
}

CSS = """
@font-face{font-family:'P';font-weight:45 920;src:url('%s') format('woff2-variations');}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'P',sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-0.02em;color:#0f172a;word-break:keep-all}
""" % FONT
CHECK = '<i><svg viewBox="0 0 24 24"><path d="m5 12 5 5L20 7"/></svg></i>'

def thumb_html(b):
    return """<!doctype html><html><head><meta charset="utf-8"><style>%(css)s
.c{width:750px;height:750px;background:#fff;padding:46px 48px 44px;display:flex;flex-direction:column}
.hd{display:flex;align-items:center;gap:12px;height:56px}
.lg{width:46px;height:46px;border-radius:13px;background:linear-gradient(135deg,#12a86a,#0b7a4b);display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px rgba(16,163,102,.3)}
.lg svg{width:25px;height:25px;stroke:#fff;stroke-width:2.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
.im{height:46px;width:auto;display:block}
.im.wide{height:40px}
.br b{display:block;font-size:27px;font-weight:800;line-height:1}
.br small{display:block;margin-top:4px;font-size:11.5px;font-weight:800;letter-spacing:.12em;color:#64748b}
.br2 small{margin-top:0;padding-left:4px;border-left:1px solid #e2e8f0;padding:4px 0 4px 12px;letter-spacing:.04em;font-size:13px}
.dm{margin-left:auto;font-size:17px;font-weight:700;color:%(acc)s}
.pn{position:relative;overflow:hidden;margin-top:30px;height:330px;border-radius:30px;padding:30px 34px;color:#fff;
 background:radial-gradient(420px 260px at 100%% 0%%,rgba(%(glow)s,.28),rgba(%(glow)s,0) 70%%),linear-gradient(140deg,%(g1)s 0%%,%(g2)s 55%%,%(g3)s 100%%);
 box-shadow:0 30px 60px -30px rgba(%(shadow)s,.7)}
.pn:after{content:"";position:absolute;right:-90px;bottom:-120px;width:330px;height:330px;border-radius:50%%;border:1px solid rgba(255,255,255,.14)}
.t1{display:flex;align-items:center;gap:10px;font-size:20px;font-weight:800}
.t1 i{display:flex;width:30px;height:30px;border-radius:9px;background:rgba(255,255,255,.16);align-items:center;justify-content:center}
.t1 svg{width:17px;height:17px;stroke:#fff;stroke-width:2.4;fill:none;stroke-linecap:round;stroke-linejoin:round}
.pl{display:flex;gap:8px;margin-top:14px}
.pl span{padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.22);font-size:14.5px;font-weight:700;color:%(chip)s}
.big{margin-top:22px;display:flex;align-items:baseline;gap:10px}
.big b{font-size:112px;font-weight:850;letter-spacing:-0.05em;line-height:.95}
.big span{font-size:38px;font-weight:800}
.big em{font-style:normal;font-size:24px;font-weight:700;color:rgba(%(soft)s,.8)}
.big2{margin-top:20px}
.big2 b{display:block;font-size:56px;font-weight:850;letter-spacing:-0.045em;line-height:1.1}
.ft{position:absolute;left:34px;right:34px;bottom:28px;display:flex;align-items:flex-end;justify-content:space-between}
.ft small{font-size:15px;font-weight:700;color:rgba(%(soft)s,.75)}
.ft strong{font-size:22px;font-weight:800;letter-spacing:-0.02em;color:%(strong)s}
.ti{margin-top:34px;font-size:33px;font-weight:850;letter-spacing:-0.035em}
.ck{margin-top:16px;display:flex;flex-direction:column;gap:10px}
.ck p{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:600;color:#334155}
.ck i{display:flex;width:24px;height:24px;border-radius:50%%;background:%(chk)s;align-items:center;justify-content:center;flex-shrink:0}
.ck svg{width:14px;height:14px;stroke:#fff;stroke-width:3.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
</style></head><body><div class="c">
<div class="hd">%(head)s<span class="dm">%(dom)s</span></div>
<div class="pn">
 <div class="t1"><i><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg></i>AI 작성률 자동 개선</div>
 <div class="pl"><span>결제 즉시 시작</span><span>문서 전체 개선</span><span>개선 결과물 이메일로 5분 이내 발송</span></div>
 <div class="big2"><b>%(big1)s</b><b>%(big2)s</b></div>
 <div class="ft"><small>한글 · 워드 · PDF · 텍스트</small><strong>5분 이내 개선 완료</strong></div>
</div>
<p class="ti">AI 작성률 자동 개선</p>
<div class="ck"><p>%(c1)s%(ck1)s</p><p>%(c2)s%(ck2)s</p></div>
</div></body></html>""" % dict(dict(ck1="올린 것과 같은 형식의 파일을 화면과 메일로 받아요", ck2="개선 전후 AI 작성률을 함께 알려 드려요", big1="AI 작성률 개선", big2="원문 의미 유지"), **dict(b, css=CSS, c1=CHECK, c2=CHECK))

def guide_html(b):
    return """<!doctype html><html><head><meta charset="utf-8"><style>%(css)s
.g{width:1200px;height:800px;padding:64px 72px 56px;display:flex;flex-direction:column;background:radial-gradient(700px 420px at 90%% 0%%,rgba(%(glow)s,.14),rgba(%(glow)s,0) 70%%),linear-gradient(180deg,#f5f7fa,#ffffff)}
.hd{display:flex;align-items:center;gap:14px;height:56px}
.im{height:50px;width:auto;display:block}
.im.wide{height:44px}
.br b{display:block;font-size:30px;font-weight:800;line-height:1}
.br small{display:block;margin-top:5px;font-size:12px;font-weight:800;letter-spacing:.12em;color:#64748b}
.br2 small{margin-top:0;border-left:1px solid #e2e8f0;padding:4px 0 4px 14px;letter-spacing:.04em;font-size:14px}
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
<h1>AI 작성률 자동 개선 <em>이용 안내</em></h1>
<p class="sub">결제가 끝나면 결제한 창에서 문서 개선이 바로 시작돼요.<br>창을 닫았다면 결제 완료 메일의 <b>개선된 문서 받기</b> 단추를 눌러 주세요.</p>
<div class="st">
 <div class="s"><em>STEP 01</em><b>결제 완료</b><p>결제가 확인되면 메일로도 이어서 받는 단추를 보내 드려요.</p></div>
 <div class="s"><em>STEP 02</em><b>자동 개선</b><p>검사한 문서의 AI 패턴 문장을 엔진이 바로 다듬어요. 보통 5분 이내.</p></div>
 <div class="s"><em>STEP 03</em><b>파일 받기</b><p>올린 것과 같은 형식의 파일을 화면에서 내려받고 메일로도 받아요.</p></div>
 <div class="s"><em>STEP 04</em><b>확인하기</b><p>개선 전후 AI 작성률을 보고, 숫자 · 인용 · 고유명사는 원문과 대조해요.</p></div>
</div>
<div class="ft"><span>%(help)s</span><span>%(name)s · %(dom)s</span></div>
</div></body></html>""" % dict(b, css=CSS)

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else await p.chromium.launch()
        only = [x for x in sys.argv[1:] if x in B]   # 2026.12.12: python3 render_auto.py kc → 카피클린 그림만 다시 그림
        for k, b in B.items():
            if only and k not in only:
                continue
            pg = await br.new_page(viewport={"width": 750, "height": 750}, device_scale_factor=1)
            await pg.set_content(thumb_html(b)); await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(OUT, b["file"]), type="jpeg", quality=90)
            if b["guide"]:
                pg2 = await br.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=1)
                await pg2.set_content(guide_html(b)); await pg2.wait_for_timeout(300)
                await pg2.screenshot(path=os.path.join(OUT, b["guide"]))
        await br.close()

asyncio.run(main())
print("ok")
