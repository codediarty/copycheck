# -*- coding: utf-8 -*-
"""2026.12.01 형제 세 곳(Humani · AIHuman · 카피체크) AI 작성률 자동 개선 화면 스크립트(auto.js) 만들기
대표 09:41 'Humani, AIHuman 은 카피클린 한 것처럼 풀 자동화로 19,900원 … 휴머나이 · aihuman · 카피체크 저것들은 카피클린처럼 풀 자동화로'
- 카피클린 kc-check.js(_src/skkc/src/kc) 를 그대로 가져와 브랜드에 따라 달라지는 글만 설정(CFG)으로 바꿈. 검사 · 결제 뒤 흐름 · 파일 만들기는 한 줄도 다르지 않음
  CFG 에 더한 것: brand(이름) · fileTag(받는 파일 꼬리) · prem(프리미엄 링크, 형제는 false) · priceNote · inc(결제 칸 세 줄)
  chatUrl 이 mailto: 이면 문의하기가 메일 쓰기 창(제목 · 본문 채움)으로 열림
- 카피클린 쪽 kc2.js 는 그대로(이 파일은 docs/assets/auto.js 로 따로 나감)
  python3 _src/auto/mk_auto.py  ->  docs/assets/auto.js  (지문 출력)"""
import hashlib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(REPO, "_src", "skkc", "src", "kc", "kc-check.js")
OUT = os.path.join(REPO, "docs", "assets", "auto.js")

js = open(SRC, encoding="utf-8").read()

def rep(a, b, n=1):
    global js
    c = js.count(a)
    assert c == n, (c, a[:80])
    js = js.replace(a, b)

HEAD = ("/* 형제판 auto.js(2026.12.01): 아래 카피클린 kc-check.js 를 그대로 쓰고 브랜드 글만 설정(CFG.brand · fileTag · prem · priceNote · inc)으로 바꾼 판.\n"
        "   만드는 곳 copycheck 저장소 _src/auto/mk_auto.py. 이 파일을 직접 고치지 말고 kc-check.js 를 고친 뒤 다시 만들 것 */\n")
js = HEAD + js

rep("  function won() { return n2(CFG.price || 39000) + '원'; }\n",
    "  function won() { return n2(CFG.price || 39000) + '원'; }\n"
    "  function BN() { return CFG.brand || '카피클린'; }   /* 형제판: 브랜드 이름 */\n"
    "  function PREM() { return CFG.prem !== false; }      /* 형제판: 프리미엄(사람 첨삭) 링크는 카피클린만 */\n")
rep("M.critName = String(M.critName || '').replace(/AIMarker/g, '카피클린');", "M.critName = String(M.critName || '').replace(/AIMarker/g, BN());")
rep("'<div class=\"kc-price\"><b>' + n2(CFG.price || 39000) + '<i>원</i></b><span>문서 1건 · 20만 자까지</span></div>' +",
    "'<div class=\"kc-price\"><b>' + n2(CFG.price || 39000) + '<i>원</i></b><span>' + esc(CFG.priceNote || '문서 1건 · 20만 자까지') + '</span></div>' +")
rep("'<ul class=\"kc-inc\"><li>' + ico('check') + '블라인드된 문장까지 한 번에 개선</li><li>' + ico('check') + '올린 파일과 같은 형식으로 받기</li><li>' + ico('check') + '결제 후 바로 시작, 몇 분이면 끝</li></ul>' +",
    "'<ul class=\"kc-inc\">' + (CFG.inc || ['블라인드된 문장까지 한 번에 개선', '올린 파일과 같은 형식으로 받기', '결제 후 바로 시작, 몇 분이면 끝']).map(function (x) { return '<li>' + ico('check') + esc(x) + '</li>'; }).join('') + '</ul>' +")
rep("              '<div class=\"kc-cta__links\"><a href=\"' + esc(CFG.chatUrl || 'https://skcdesk.channel.io/home') + '\" data-kc-chat=\"prem\" target=\"_blank\" rel=\"noopener\">전문 에디터 직접 첨삭 · 프리미엄(별도 견적)' + ico('arrow') + '</a></div>'\n",
    "              (PREM() ? '<div class=\"kc-cta__links\"><a href=\"' + esc(CFG.chatUrl || 'https://skcdesk.channel.io/home') + '\" data-kc-chat=\"prem\" target=\"_blank\" rel=\"noopener\">전문 에디터 직접 첨삭 · 프리미엄(별도 견적)' + ico('arrow') + '</a></div>' : '')\n")
rep("L.push('[카피클린 검사 결과] AI 작성률 '", "L.push('[' + BN() + ' 검사 결과] AI 작성률 '")
rep("    L.push('전문 에디터 직접 첨삭(프리미엄) 견적을 받고 싶어요.');", "    L.push(PREM() ? '전문 에디터 직접 첨삭(프리미엄) 견적을 받고 싶어요.' : '자동 개선 문의예요.');")
rep("    if (!ok) { copyText(m); window.open(CFG.chatUrl || 'https://skcdesk.channel.io/home', '_blank', 'noopener'); }",
    "    if (!ok) { var u = CFG.chatUrl || 'https://skcdesk.channel.io/home'; if (/^mailto:/i.test(u)) { location.href = u + (u.indexOf('?') < 0 ? '?' : '&') + 'subject=' + encodeURIComponent(BN() + ' 문의') + '&body=' + encodeURIComponent(m); } else { copyText(m); window.open(u, '_blank', 'noopener'); } }")
n = js.count("'카피클린 자동 개선")
assert n == 10, n
js = js.replace("'카피클린 자동 개선", "BN() + ' 자동 개선")
rep("var name = function (ext) { return base + '_카피클린.' + ext; };", "var name = function (ext) { return base + '_' + (CFG.fileTag || '카피클린') + '.' + ext; };")
rep("</button><a href=\"' + esc(CFG.chatUrl || 'https://skcdesk.channel.io/home') + '\" target=\"_blank\" rel=\"noopener\" data-kc-chat=\"fin\" data-kc-msg=\"전문 에디터 직접 첨삭(프리미엄) 견적을 받고 싶어요.\">전문 에디터 직접 첨삭 · 프리미엄' + ico('arrow') + '</a></div>' +",
    "</button>' + (PREM() ? '<a href=\"' + esc(CFG.chatUrl || 'https://skcdesk.channel.io/home') + '\" target=\"_blank\" rel=\"noopener\" data-kc-chat=\"fin\" data-kc-msg=\"전문 에디터 직접 첨삭(프리미엄) 견적을 받고 싶어요.\">전문 에디터 직접 첨삭 · 프리미엄' + ico('arrow') + '</a>' : '') + '</div>' +")
# 남은 '카피클린' 은 주석과 BN() 기본값뿐이어야 함
left = [l for l in js.split("\n") if "카피클린" in l and not l.strip().startswith(("/*", "*", "//")) and "BN()" not in l and "|| '카피클린'" not in l]
left = [l for l in left if not re.match(r"^\s{3,}\S", l) or "'" in l]
bad = [l for l in left if re.search(r"'[^']*카피클린[^']*'", l) and "|| '카피클린'" not in l]
assert not bad, bad[:3]
open(OUT, "w", encoding="utf-8", newline="").write(js)
print("auto.js", len(js), hashlib.sha256(js.encode("utf-8")).hexdigest()[:16])
