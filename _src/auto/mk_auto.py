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
# 2026.12.12 대표 '정가 99,000원인데 61% 할인돼서 60,000원 할인 혜택 … 다른 할인 상품도 담백하지만 정가가 잘 보이게': 정가 · 할인율 · 할인 금액 줄을
#   kc-check.js 가 CFG.was · CFG.priceNote 로 직접 그림(형제도 같은 모양). 예전 바꿔 넣기 대신 그 줄이 있는지만 봄
assert js.count("(wasN() ? '<p class=\"kc-was\"><span>정가</span><s>' + n2(wasN()) + '원</s><em>' + offPct() + '% 할인</em></p>' : '')") == 1
assert js.count("esc(CFG.priceNote || '문서 1건')") == 1
# 2026.12.12 15:18 대표 표: 카피클린 결제 칸 네 줄을 바꾸면서 kc-check.js 가 CFG.inc 를 직접 씀(형제는 예전처럼 CFG.inc). 예전 바꿔 넣기 대신 있는지만 봄
assert js.count("'<ul class=\"kc-inc\">' + (CFG.inc || ['원문 의미는 그대로, AI 패턴만 정밀 개선', '카피킬러에서도 AI 작성률 감소', '원본 파일 형식 유지', 'AI 작성률 결과확인서 제공', '결제 즉시 시작 · 평균 5분 안에 이메일로 받기']).map(function (x) { return '<li>' + ico('check') + esc(x === '블라인드된 문장까지 문서 전체 개선' ? '가려진 문장까지 문서 전체 개선' : x) + '</li>'; }).join('') + '</ul>' +") == 1   # 2026.12.19 대표 22:56 문구
# 2026.12.12 15:41 대표: 결과 칸 맨 아래 프리미엄 링크를 kc-check.js 에서 뺐으므로 형제판 바꿔 넣기도 없음(없는지만 봄)
assert js.count('data-kc-chat=\"prem\"') == 0
# 12.01 12:21 대표 '성균관컨설팅으로 갑자기 보이니까 쿠션멘트': 결제 단추 아래 작은 글을 형제는 '결제는 ○○ 운영사 성균관컨설팅의 안전결제로 진행돼요.'(CFG.fine)
# 2026.12.19 대표 23:00 '성균관컨설팅 안전결제를 통해 진행되며, 결제 완료 즉시 자동 개선이 시작됩니다. 이렇게 해줘': 다섯 곳 모두 같은 글(CFG.fine 은 안 씀)
assert js.count("'<p class=\"kc-cta__fine\">성균관컨설팅 안전결제를 통해 진행되며, 결제 완료 즉시 자동 개선이 시작됩니다.</p>' +") == 1
rep("L.push('[카피클린 검사 결과] AI 작성률 '", "L.push('[' + BN() + ' 검사 결과] AI 작성률 '")
rep("    L.push('전문 에디터 직접 첨삭(프리미엄) 견적을 받고 싶어요.');", "    L.push(PREM() ? '전문 에디터 직접 첨삭(프리미엄) 견적을 받고 싶어요.' : '자동 개선 문의예요.');")
rep("    if (!ok) { copyText(m); window.open(CFG.chatUrl || 'https://skcdesk.channel.io/home', '_blank', 'noopener'); }",
    "    if (!ok) { var u = CFG.chatUrl || 'https://skcdesk.channel.io/home'; if (/^mailto:/i.test(u)) { location.href = u + (u.indexOf('?') < 0 ? '?' : '&') + 'subject=' + encodeURIComponent(BN() + ' 문의') + '&body=' + encodeURIComponent(m); } else { copyText(m); window.open(u, '_blank', 'noopener'); } }")
n = js.count("'카피클린 자동 개선")
assert n == 10, n
js = js.replace("'카피클린 자동 개선", "BN() + ' 자동 개선")
# 2026.12.02 받는 파일 이름은 카피클린 · 형제 모두 '원본 이름_개선본.확장자'(대표 12:43). kc-check.js 에서 바꿨으므로 여기서는 그대로인지만 봄(CFG.fileTag 는 안 씀)
assert js.count("var name = function (ext) { return kcOutName(job.name || '문서', ext); };") == 1   # 2026.12.19: 차수 이름(_개선본 · _2차개선본)
rep("</button><a href=\"' + esc(CFG.chatUrl || 'https://skcdesk.channel.io/home') + '\" target=\"_blank\" rel=\"noopener\" data-kc-chat=\"fin\" data-kc-msg=\"전문 에디터 직접 첨삭(프리미엄) 견적을 받고 싶어요.\">전문 에디터 직접 첨삭 · 프리미엄' + ico('arrow') + '</a></div>' +",
    "</button>' + (PREM() ? '<a href=\"' + esc(CFG.chatUrl || 'https://skcdesk.channel.io/home') + '\" target=\"_blank\" rel=\"noopener\" data-kc-chat=\"fin\" data-kc-msg=\"전문 에디터 직접 첨삭(프리미엄) 견적을 받고 싶어요.\">전문 에디터 직접 첨삭 · 프리미엄' + ico('arrow') + '</a>' : '') + '</div>' +")
# 남은 '카피클린' 은 주석과 BN() 기본값뿐이어야 함
left = [l for l in js.split("\n") if "카피클린" in l and not l.strip().startswith(("/*", "*", "//")) and "BN()" not in l and "|| '카피클린'" not in l]
left = [l for l in left if not re.match(r"^\s{3,}\S", l) or "'" in l]
bad = [l for l in left if re.search(r"'[^']*카피클린[^']*'", l) and "|| '카피클린'" not in l]
assert not bad, bad[:3]
open(OUT, "w", encoding="utf-8", newline="").write(js)
print("auto.js", len(js), hashlib.sha256(js.encode("utf-8")).hexdigest()[:16])

# ---------- 세 저장소로 내보내기(12.01): auto.js · 브랜드 색 auto.css · auto_home.py · auto_kc.json(검사 칸 글 · 판 번호) · 결제 카드 그림 ----------
import json, shutil, sys
sys.path.insert(0, HERE)
import auto_home as AH  # noqa: E402
KC = os.path.join(REPO, "_src", "skkc", "src", "kc")
CODE = os.path.dirname(REPO)
DEST = {"hm": os.path.join(CODE, "humani"), "ah": os.path.join(CODE, "aihuman"), "cc": REPO}
# 2026.12.07 한국휴머나이징(hg) 더함(대표 17:26 '자동화로 전환 · 19000원'). 형제 셋의 auto.js · auto.css · auto_kc.json 은 예전과 한 글자도 다르지 않게,
#   hg 는 손님 글에 '자동'이 없는 auto.js(아래 HG_JS)와 hg 만의 auto_kc.json 을 받음
DEST_HG = {"hg": os.path.join(CODE, "humanizing")}
HG_JS = [("BN() + ' 자동 개선", "BN() + ' 문서 개선", 10), ("'자동 개선 문의예요.'", "'문서 개선 문의예요.'", 1), ("'자동 진행'", "'개선 진행 중'", 2),
         ("'자동 개선 주문을 찾지 못했어요'", "'문서 개선 주문을 찾지 못했어요'", 1)]   # 2026.12.19 기본 네 줄 · 입금 대기 글은 kc-check.js 에서 바뀌어 뺌


def hg_js(t):
    for a, b, n in HG_JS:
        assert t.count(a) == n, (t.count(a), a)
        t = t.replace(a, b)
    # 주석(/* */)을 뺀 코드의 따옴표 안 글에 '자동'이 남으면 멈춤
    code = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    for ln in code.split("\n"):
        if ln.strip().startswith("//"):
            continue
        ln2 = re.sub(r"자동 삭제|자동 발송|자동 개선이 시작|<br>자동 개선</span>", "", ln)   # 2026.12.19 대표가 직접 쓴 문구(문서 보안 및 자동 삭제 · 이메일 자동 발송 · 결제 완료 즉시 자동 개선이 시작 · 결제 즉시 자동 개선)는 그대로
        assert not re.search(r"'[^'\n]*자동[^'\n]*'", ln2), ln[:160]
    return "/* '자동' 글 뺀 판(2026.12.07 한국휴머나이징, 12.14 형제 넷 모두): 손님에게 보이는 '자동' 글만 바꿈(문서 개선 · 바로). 동작은 형제판과 같음 */\n" + t
SHOP = os.path.join(REPO, "_src", "skkc", "shop", "auto")
sha8 = lambda t: hashlib.sha256(t.encode("utf-8")).hexdigest()[:8]


def css_min(t):
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    t = re.sub(r"\s*\n\s*", "\n", t)
    t = re.sub(r"[ \t]+", " ", t)
    return t.strip() + "\n"


def brand_css(k):
    b = AH.BR[k]
    kc = open(os.path.join(KC, "kc.css"), encoding="utf-8").read()
    keep = ".kc .is-s { --kcb: #10a366; --kct: #e7f7ef; }"   # 안전 판정 초록은 그대로(뜻을 나타내는 색)
    assert kc.count(keep) == 1
    kc = kc.replace(keep, "@@KEEP@@")
    for x, y in b["pal"].items():
        kc = kc.replace(x, y)
    kc = kc.replace("@@KEEP@@", keep)
    assert "#0b7a4b" not in kc.split("*/", 1)[1], k
    c = b["c"]
    h = c["b"].lstrip("#")
    rgb = ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))
    root = ":root{--au-b:%s;--au-d:%s;--au-ink:%s;--au-l:%s;--au-m:%s;--au-g1:%s;--au-g2:%s;--au-g3:%s;--au-acc:%s;--au-sh:rgba(%s,.55)}\n" % (
        c["b"], c["d"], c["ink"], c["l"], c["m"], c["g1"], c["g2"], c["g3"], c["acc"], rgb)
    lay = open(os.path.join(HERE, "auto_layout.css"), encoding="utf-8").read()
    return "/* %s 자동 개선 화면(2026.12.01) · 만드는 곳 copycheck _src/auto/mk_auto.py */\n" % b["name"] + root + css_min(kc) + css_min(lay)


tool = open(os.path.join(KC, "tool.html"), encoding="utf-8").read()
tool = re.sub(r"<!--.*?-->", "", tool, flags=re.S)
tool = re.sub(r">\s+<", "><", tool).strip()
css = {k: brand_css(k) for k in DEST}
js_hg = hg_js(js)   # 12.14 넷 모두 이 판(대표 '자동이라는 말이 싫다', 12.03 규칙)
meta = {"tool": tool, "js_ver": sha8(js_hg), "css_ver": {k: sha8(v) for k, v in css.items()}}
css_hg = {k: brand_css(k) for k in DEST_HG}
meta_hg = {"tool": tool, "js_ver": sha8(js_hg), "css_ver": {k: sha8(v) for k, v in css_hg.items()}}
for k, repo in DEST.items():
    os.makedirs(os.path.join(repo, "docs", "assets", "img"), exist_ok=True)
    open(os.path.join(repo, "docs", "assets", "auto.js"), "w", encoding="utf-8", newline="").write(js_hg)   # 12.14 카피체크도 같은 판
    open(os.path.join(repo, "docs", "assets", "auto.css"), "w", encoding="utf-8", newline="").write(css[k])
    shutil.copyfile(os.path.join(HERE, "auto_home.py"), os.path.join(repo, "_src", "auto_home.py"))
    shutil.copyfile(os.path.join(HERE, "auto_pages.py"), os.path.join(repo, "_src", "auto_pages.py"))
    json.dump(meta, open(os.path.join(repo, "_src", "auto_kc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    shutil.copyfile(os.path.join(SHOP, k + "-auto-0.jpg"), os.path.join(repo, "docs", "assets", "img", "auto-card.jpg"))
    print(k, repo, "css", len(css[k]), meta["css_ver"][k])
for k, repo in DEST_HG.items():
    os.makedirs(os.path.join(repo, "docs", "assets", "img"), exist_ok=True)
    open(os.path.join(repo, "docs", "assets", "auto.js"), "w", encoding="utf-8", newline="").write(js_hg)
    open(os.path.join(repo, "docs", "assets", "auto.css"), "w", encoding="utf-8", newline="").write(css_hg[k])
    shutil.copyfile(os.path.join(HERE, "auto_home.py"), os.path.join(repo, "_src", "auto_home.py"))
    json.dump(meta_hg, open(os.path.join(repo, "_src", "auto_kc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    shutil.copyfile(os.path.join(SHOP, k + "-auto-0.jpg"), os.path.join(repo, "docs", "assets", "img", "auto-card.jpg"))
    print(k, repo, "js", len(js_hg), meta_hg["js_ver"], "css", len(css_hg[k]), meta_hg["css_ver"][k])

# 2026.12.20 손님에게 나가는 스크립트는 마지막에 줄여서 내보냄(동작 · 속도 그대로, 크기 약 30% 줄어듦)
import subprocess, sys
subprocess.run([sys.executable, os.path.join(HERE, "min_js.py")], check=True)
