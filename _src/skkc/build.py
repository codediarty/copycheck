# -*- coding: utf-8 -*-
"""성균관컨설팅(skkc.co.kr) 카피클린 두 쪽 새 디자인 코드 만들기
  python3 build.py
  -> dist/ai-detector_widget.html (아임웹 코드 위젯 w20260708a3f8e71b2ea81 에 넣을 전체 코드: 새 첫 화면 + 예전 차별점 그대로)
  -> dist/ai-humanizer_widget.html (아임웹 /ai-humanizer 새 코드 위젯 전체 코드)
  -> dist/preview_*.html (로컬 확인용, 아임웹 머리글 흉내 + 로컬 글꼴)
CSS 는 src/*.css 에 보통으로 쓰고, 아임웹 기본 CSS 에 지지 않게 모든 선언에 !important 를 붙임(@keyframes 안은 빼고)."""
import os
import json
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
DIST = os.path.join(HERE, "dist")
os.makedirs(DIST, exist_ok=True)
FONT_LINK = '<link href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable.min.css" rel="stylesheet">'
LOCAL_FONT = "file:///home/claude/ccwork/node_modules/pretendard/dist/web/variable/woff2/PretendardVariable.woff2"


def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def split_decls(body):
    out, cur, depth, q = [], "", 0, None
    for ch in body:
        if q:
            cur += ch
            if ch == q:
                q = None
            continue
        if ch in "\"'":
            q = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == ";" and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    return out


def importantize(css):
    """선언마다 !important. @media 안쪽도, @keyframes 안쪽은 그대로"""
    css = strip_comments(css)
    res, i, n = [], 0, len(css)
    stack = []   # 'kf' | 'at' | 'rule'
    buf = ""
    while i < n:
        ch = css[i]
        if ch == "{":
            sel = buf.strip()
            if sel.startswith("@keyframes") or sel.startswith("@-webkit-keyframes"):
                stack.append("kf")
            elif sel.startswith("@"):
                stack.append("at")
            else:
                stack.append("rule")
            res.append(buf + "{")
            buf = ""
        elif ch == "}":
            kind = stack.pop() if stack else "rule"
            in_kf = "kf" in stack or kind == "kf"
            if kind == "rule" and not in_kf:
                decls = []
                for d in split_decls(buf):
                    d = d.strip()
                    if not d:
                        continue
                    if "!important" not in d and ":" in d:
                        d = d + " !important"
                    decls.append(d)
                res.append(" " + "; ".join(decls) + (" " if decls else "") + "}")
            else:
                res.append(buf + "}")
            buf = ""
        else:
            buf += ch
        i += 1
    res.append(buf)
    out = "".join(res)
    out = re.sub(r"\n\s*\n+", "\n", out)
    return out.strip()


DET_ONLY = ("ccd-offer", "ccd-gauge", "ccd-scale", "ccd-mini", "ccd-lines", "ccd-verdict", "ccd-card__top", "ccd-judge")


def drop_rules(css, names):
    """선택자 전부가 names 가운데 하나를 품은 규칙은 뺌(빈 @media 도 뺌)"""
    out, i, n = [], 0, len(css)
    def block_end(j):
        d = 0
        while j < n:
            if css[j] == "{":
                d += 1
            elif css[j] == "}":
                d -= 1
                if d == 0:
                    return j
            j += 1
        return n - 1
    while i < n:
        j = css.find("{", i)
        if j < 0:
            out.append(css[i:])
            break
        sel = css[i:j]
        k = block_end(j)
        body = css[j + 1:k]
        s2 = sel.strip()
        if s2.startswith("@media"):
            inner = drop_rules(body, names)
            if inner.strip():
                out.append(sel + "{" + inner + "}")
        elif s2.startswith("@"):
            out.append(css[i:k + 1])
        else:
            parts = [x.strip() for x in s2.split(",")]
            if not all(any(nm in x for nm in names) for x in parts):
                out.append(css[i:k + 1])
        i = k + 1
    return "".join(out)


def prune_unused(css, used, js_text=""):
    """2026.11.28 카피클린 새 판: 쪽에 없는 class 만 쓰는 선택자를 뺌(위젯 크기 줄이기).
    선택자 안 class 가 모두 쪽 HTML 에 있거나 · 스크립트 글에 나오거나 · is- 로 시작하면 남김. :not() · :is() · :where() · :has() 안은 따지지 않음"""
    out, i, n = [], 0, len(css)
    def block_end(j):
        d = 0
        while j < n:
            if css[j] == "{":
                d += 1
            elif css[j] == "}":
                d -= 1
                if d == 0:
                    return j
            j += 1
        return n - 1
    def ok(sel):
        s = re.sub(r":(?:not|is|where|has)\([^()]*\)", "", sel)
        for c in re.findall(r"\.([A-Za-z_][\w-]*)", s):
            if c in used or c.startswith("is-") or ("'" + c in js_text or " " + c in js_text or '"' + c in js_text):
                continue
            return False
        return True
    while i < n:
        j = css.find("{", i)
        if j < 0:
            out.append(css[i:])
            break
        sel = css[i:j]
        k = block_end(j)
        body = css[j + 1:k]
        s2 = sel.strip()
        if s2.startswith("@media") or s2.startswith("@supports"):
            inner = prune_unused(body, used, js_text)
            if inner.strip():
                out.append(sel + "{" + inner + "}")
        elif s2.startswith("@"):
            out.append(css[i:k + 1])
        else:
            parts = [x.strip() for x in s2.split(",")]
            keep = [x for x in parts if ok(x)]
            if keep:
                out.append(",".join(keep) + "{" + body + "}")
        i = k + 1
    return "".join(out)


def html_classes(h):
    used = set()
    for m in re.findall(r'class="([^"]*)"', h):
        used.update(m.split())
    return used


def minify(css):
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};])\s*", r"\1", css)
    css = css.replace(";}", "}")
    return css.strip()


def compact_html(h):
    h = re.sub(r"<!--.*?-->", "", h, flags=re.S)
    h = re.sub(r">\s+<", "><", h)
    return h.strip()


def old_detector_parts():
    """예전 코드에서 차별점(.ccx .cc-diff …)에 쓰이는 CSS · HTML 만 그대로 남김"""
    s = open(os.path.join(HERE, "backup", "ai-detector_w20260708a3f8e71b2ea81_before_20261126.html"), encoding="utf-8").read()
    css = s[s.index("<style>") + 7:s.index("</style>")]
    keep = []
    # 리셋 · 뿌리 · 링크 · svg
    a = css.index("/* 네임스페이스 리셋 */")
    b = css.index("/* ═══════════ 1. HERO")
    keep.append(css[a:b])
    c = css.index("/* ═══════════ 2. 차별점")
    d = css.index("/* ═══════════ 반응형")
    keep.append(css[c:d])
    keep.append("@media (max-width: 1100px) {\n  .ccx .cc-diff__grid { grid-template-columns: repeat(2, 1fr) !important; }\n}\n"
                "@media (max-width: 768px) {\n  .ccx .cc-diff { padding: 56px 18px 72px !important; }\n  .ccx .cc-diff__title { font-size: 26px !important; margin-bottom: 32px !important; }\n  .ccx .cc-diff__grid { grid-template-columns: 1fr !important; }\n}\n")
    html = s[s.index('<section class="cc-diff">'):s.rindex("</section>") + len("</section>")]
    # 2026.11.26 사용자 요청: 'AI 의심' 대신 'AI 패턴'
    html = html.replace("직관적인 리포트로 AI 사용 의심<br>현황을 쉽게 확인", "직관적인 리포트로 AI 패턴<br>현황을 쉽게 확인")
    return "".join(keep), '<div class="ccx">' + html + "</div>"


def page_preview(title, widget_code, after=""):
    code = widget_code.replace(FONT_LINK, "")
    return ("<!doctype html><html lang='ko'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>%s</title>"
            "<style>@font-face{font-family:'Pretendard Variable';font-weight:45 920;src:url('%s') format('woff2-variations');}"
            "body{margin:0;font-family:'Malgun Gothic',sans-serif;color:#363636;background:#fff}"
            ".imw-hd{position:sticky;top:0;z-index:50;height:108px;background:#fff;border-bottom:1px solid #eee;display:flex;align-items:center;justify-content:space-between;padding:0 260px 0 265px;font:600 16px 'Pretendard Variable',sans-serif}"
            ".imw-hd b{font-size:26px;color:#1d3b8b}.imw-hd nav{display:flex;gap:38px}.imw-hd i{font-style:normal;background:#1a5cf5;color:#fff;padding:12px 20px;border-radius:99px;font-size:14px}"
            "h1,h2,h3,p{margin:0 0 10px}a{color:#363636}ul{padding-left:30px}"
            "@media(max-width:900px){.imw-hd{padding:0 18px;height:64px}.imw-hd nav{display:none}}</style></head><body>"
            "<div class='imw-hd'><b>성균관컨설팅</b><nav><span>산학연 연구소</span><span>컨설팅 분야</span><span>컨설팅 의뢰</span><span>카피 클린</span><span>커뮤니티</span></nav><i>마이페이지</i></div>"
            "<div class='widget-code'>%s</div>%s</body></html>") % (title, LOCAL_FONT, code, after)


def build_detector():
    new_css = minify(importantize(open(os.path.join(SRC, "detector.css"), encoding="utf-8").read()))
    hero = compact_html(open(os.path.join(SRC, "detector_hero.html"), encoding="utf-8").read())
    old_css, old_html = old_detector_parts()
    old_css = strip_comments(old_css).strip()
    code = "%s\n<style>\n%s\n%s\n</style>\n%s\n%s" % (FONT_LINK, new_css, old_css, hero, compact_html(old_html))
    open(os.path.join(DIST, "ai-detector_widget.html"), "w", encoding="utf-8").write(code)
    after = ("<div style='background:#fff;padding:60px 0;text-align:center;font:700 30px Pretendard Variable'>실제 분석 결과 기반 정밀 진단(예전 쪽 그대로)</div>")
    open(os.path.join(DIST, "preview_detector.html"), "w", encoding="utf-8").write(page_preview("ai-detector preview", code, after))
    return len(code)


# /ai-humanizer 아래 칸 바탕(.cch) 가운데 /ai-detector 아래 칸에서 쓰지 않는 것(첫 화면 .ccd, 그 쪽에만 있는 위젯 숨김 · 머리글 틈 · 카피체크 줄 등)
CCH_UNUSED = (".ccd", "#inline_header", "#w2026", ".cch-rel", ".cch-case", ".cch-compare", ".cch-cmp", ".cch-bar", ".cch-proof",
              ".cch-why", ".cch-stats", ".cch-stat", ".cch-src", ".cch-est__card", ".cch-est__lead", ".cch-crit", ".cch-notice",
              ".cch-promise", ".cch-pr", ".cch-faq", ".cch-qa", ".cch-more", ".cch-quote--ans", ".cch-final__sub")


def build_detector_more():
    """2026.11.27 /ai-detector 아래 그림 9장 대신 글자로 만든 칸(새 코드 위젯, 섹션 s202607082cb706dd1f142 맨 아래)"""
    hcss = open(os.path.join(SRC, "humanizer.css"), encoding="utf-8").read()
    base = hcss[hcss.index("/* ── 아래 칸(.cch) ── */"):]
    base = drop_rules(importantize(base), CCH_UNUSED)
    more = importantize(open(os.path.join(SRC, "detector_more.css"), encoding="utf-8").read())
    css = minify(base + "\n" + more)
    html = compact_html(open(os.path.join(SRC, "detector_more.html"), encoding="utf-8").read())
    code = "%s\n<style>\n%s\n</style>\n%s" % (FONT_LINK, css, html)
    open(os.path.join(DIST, "ai-detector_more_widget.html"), "w", encoding="utf-8").write(code)
    # 로컬 확인용: 첫 화면 + (가운데 예전 칸 자리) + 새 아래 칸 + (자주 묻는 질문 자리)
    hero = open(os.path.join(DIST, "ai-detector_widget.html"), encoding="utf-8").read().replace(FONT_LINK, "")
    mid = ("<div style='background:#f7f9fc;padding:70px 0;text-align:center;font:700 26px Pretendard Variable;color:#94a3b8'>"
           "(가운데 예전 칸 세 개: 실제 분석 결과 기반 정밀 진단 · 제출 전 점검 · 4단계 프로세스, 그대로)</div>")
    faq = ("<div style='background:#fff;padding:70px 0;text-align:center;font:700 26px Pretendard Variable;color:#94a3b8'>(자주 묻는 질문, 그대로)</div>")
    open(os.path.join(DIST, "preview_detector_full.html"), "w", encoding="utf-8").write(
        page_preview("ai-detector full preview", hero, mid + "<div class='widget-code'>" + code.replace(FONT_LINK, "") + "</div>" + faq))
    return len(code)


# /copyclean-inquiry 첫 칸에서 쓰지 않는 바탕 규칙(.cch) 더하기
INQ_UNUSED = CCH_UNUSED + (".cch-who", ".cch-quotes", ".cch-quote", ".cch-docs", ".cch-doclist", ".cch-doc", ".cch-band", ".cch-est",
                           ".cch-checks", ".cch-how", ".cch-flow", ".cch-final", ".cch-fn", ".cch-glow", ".cch-center")


def build_inquiry():
    """2026.11.27 /copyclean-inquiry 첫 칸(코드 위젯 w20260708800e3d6a4bfc5) + 아래 입력폼 모양"""
    hcss = open(os.path.join(SRC, "humanizer.css"), encoding="utf-8").read()
    base = hcss[hcss.index("/* ── 아래 칸(.cch) ── */"):]
    base = drop_rules(importantize(base), INQ_UNUSED)
    own = importantize(open(os.path.join(SRC, "inquiry.css"), encoding="utf-8").read())
    css = minify(base + "\n" + own)
    html = compact_html(open(os.path.join(SRC, "inquiry.html"), encoding="utf-8").read())
    code = "%s\n<style>\n%s\n</style>\n%s" % (FONT_LINK, css, html)
    open(os.path.join(DIST, "copyclean-inquiry_widget.html"), "w", encoding="utf-8").write(code)
    return len(code)


def build_pricing():
    """2026.11.27 /copyclean-pricing 코드 위젯(w20260708b6614391e575a): 예전 코드 그대로 + 'AI유사도 개선' 카드 단추 아래 길잡이 + 금액 고르기 칸(.ccp)"""
    old = open(os.path.join(HERE, "backup", "copyclean-pricing_w20260708b6614391e575a_before_20261127.html"), encoding="utf-8").read()
    css = minify(importantize(open(os.path.join(SRC, "pricing_pay.css"), encoding="utf-8").read()))
    block = compact_html(open(os.path.join(SRC, "pricing_pay.html"), encoding="utf-8").read())
    btn = '      개선 요청하기\n    </a>'
    assert old.count(btn) == 1
    code = old.replace(btn, btn + '\n    <a href="#ccpPay" class="ccp-jump">상담 후 안내받은 크레딧 결제하기 ↓</a>', 1)
    mark = '<!-- ===== 상세내역서 구성 ===== -->'
    assert code.count(mark) == 1
    code = code.replace(mark, "%s\n<style>\n%s\n</style>\n%s\n\n  %s" % (FONT_LINK, css, block, mark), 1)
    open(os.path.join(DIST, "copyclean-pricing_widget.html"), "w", encoding="utf-8").write(code)
    open(os.path.join(DIST, "preview_pricing.html"), "w", encoding="utf-8").write(page_preview("pricing preview", code))
    return len(code)



def build_hero():
    """2026.11.28 11:36 /pricing · /copyclean-pricing 새 첫 화면(코드 위젯). 예전 텍스트 위젯은 CSS 로 숨김(지우지 않음)"""
    css = open(os.path.join(SRC, "hero", "hero.css"), encoding="utf-8").read()
    out = {}
    for name, old_id in (("pricing", "w20260708447dc6617897e"), ("copyclean", "w202607089821035f1b604")):
        html = compact_html(open(os.path.join(SRC, "hero", name + ".html"), encoding="utf-8").read())
        hide = "\n#" + old_id + " { display: none; }\n"
        snippet = "<style>" + minify(importantize(css + hide)) + "</style>\n" + html + "\n"
        open(os.path.join(DIST, "hero_" + name + "_widget.html"), "w", encoding="utf-8", newline="").write(snippet)
        out[name] = len(snippet)
    return out

def build_pricing_tc():
    """2026.11.28 /pricing 코드 위젯(w202607083d4e39e7b756e) '의뢰자 후기' 바로 앞에 끼워 넣는 '바로 결제' 금액 칸(표시 줄 사이만 지우면 원래 위젯)"""
    html = open(os.path.join(SRC, "pricing_tc.html"), encoding="utf-8").read().strip()
    css = open(os.path.join(SRC, "pricing_tc.css"), encoding="utf-8").read()
    js = re.sub(r"/\*.*?\*/", "", open(os.path.join(SRC, "pricing_tc.js"), encoding="utf-8").read(), flags=re.S).strip()
    assert "//" not in js
    snippet = ("<!-- 2026.11.28 바로 결제 금액 칸 시작(지우면 원래 위젯, 원래 SHA-256 앞 16자 e672a3d450b6c31e) -->\r\n"
               "<style>" + minify(importantize(css)) + "</style>\r\n" + html + "\r\n" + ("<script>" + js + "</script>\r\n" if js else "") +
               "<!-- 2026.11.28 바로 결제 금액 칸 끝 -->\r\n\r\n  ")
    open(os.path.join(DIST, "pricing_tc_snippet.html"), "w", encoding="utf-8", newline="").write(snippet)
    return len(snippet)


def build_academic():
    """2026.11.27 /academic-info 학술정보 게시판 글 보기 · 목록 모양(코드 위젯 하나: 스타일 + 예전 글 정리 스크립트). 저장된 글은 그대로."""
    css = minify(importantize(open(os.path.join(SRC, "academic.css"), encoding="utf-8").read()))
    js = open(os.path.join(SRC, "academic.js"), encoding="utf-8").read()
    js = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    js = "\n".join(l.strip() for l in js.split("\n") if l.strip())
    assert "//" not in js, "아임웹이 주석으로 볼 수 있는 // 이 스크립트에 있음"
    code = "%s\n<style>\n%s\n</style>\n<script>\n%s\n</script>" % (FONT_LINK, css, js)
    open(os.path.join(DIST, "academic-info_widget.html"), "w", encoding="utf-8").write(code)
    open(os.path.join(DIST, "academic-info_test.js"), "w", encoding="utf-8").write(
        "(function(){var s=document.getElementById('acTestStyle')||document.createElement('style');s.id='acTestStyle';s.textContent=%s;document.head.appendChild(s);})();\n%s" % (json.dumps(css, ensure_ascii=False), js))
    return len(code)


# ── 2026.11.27 성균관컨설팅 소개 페이지 7곳 새 디자인(.skp) ──
SKP_ICONS = {
    # 2026.12.03 교정 · 데이터 수집 · 보고서 · 발표자료 칸
    "pen": '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
    "filetext": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "presentation": '<path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/>',
    "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    "down": '<path d="M12 5v14"/><path d="m6 13 6 6 6-6"/>',
    "chev": '<path d="m9 6 6 6-6 6"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "info": '<circle cx="12" cy="12" r="9.5"/><path d="M12 16v-4.5"/><path d="M12 8h.01"/>',
    "alert": '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "badge": '<path d="M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76z"/><path d="m9 12 2 2 4-4"/>',
    "aioff": '<rect x="4" y="7" width="16" height="12" rx="3"/><path d="M12 7V4"/><circle cx="12" cy="3" r="1"/><path d="M9 12h.01"/><path d="M15 12h.01"/><path d="M9.5 15.5h5"/><path d="M2 2l20 20"/>',
    "cap": '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/><path d="M22 10v6"/>',
    "book": '<path d="M2 4h6a4 4 0 0 1 4 4v13a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v13a3 3 0 0 1 3-3h7z"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "usercheck": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="m16 11 2 2 4-4"/>',
    "manager": '<circle cx="12" cy="8" r="4"/><path d="M4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1"/><path d="m10 14 2 3 2-3"/>',
    "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M12 7.5v4"/><path d="m12 11.5-5.2 4.6"/><path d="m12 11.5 5.2 4.6"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/><path d="M12 15v2"/>',
    "flask": '<path d="M9 3h6"/><path d="M10 3v6.5L4.6 18.6A2 2 0 0 0 6.3 21.6h11.4a2 2 0 0 0 1.7-3L14 9.5V3"/><path d="M7.5 15h9"/>',
    "building": '<rect x="4" y="2.5" width="16" height="19" rx="2"/><path d="M9 21.5v-4h6v4"/><path d="M8.5 7h.01"/><path d="M12 7h.01"/><path d="M15.5 7h.01"/><path d="M8.5 11h.01"/><path d="M12 11h.01"/><path d="M15.5 11h.01"/><path d="M8.5 15h.01"/><path d="M15.5 15h.01"/>',
    "landmark": '<path d="M3 21h18"/><path d="M5 18v-7"/><path d="M9.5 18v-7"/><path d="M14.5 18v-7"/><path d="M19 18v-7"/><path d="M12 3 3.5 8h17z"/>',
    "route": '<circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="5" r="2.5"/><path d="M8.5 19H17a3.5 3.5 0 0 0 0-7H7a3.5 3.5 0 0 1 0-7h8.5"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M16 13H8"/><path d="M16 17H8"/><path d="M10 9H8"/>',
    "list": '<path d="M9 6h11"/><path d="M9 12h11"/><path d="M9 18h11"/><path d="m3 6 1 1 2-2"/><path d="m3 12 1 1 2-2"/><path d="m3 18 1 1 2-2"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "scan": '<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><circle cx="12" cy="12" r="3"/><path d="m16 16-1.9-1.9"/>',
    "target": '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="5.5"/><circle cx="12" cy="12" r="1.5"/>',
    "briefcase": '<rect x="2.5" y="7" width="19" height="13.5" rx="2"/><path d="M16 20.5V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v15.5"/>',
    "layers": '<path d="m12 2.5 9.5 4.8-9.5 4.8-9.5-4.8z"/><path d="m2.5 12 9.5 4.8 9.5-4.8"/><path d="m2.5 16.7 9.5 4.8 9.5-4.8"/>',
    "trend": '<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
    "cpu": '<rect x="4.5" y="4.5" width="15" height="15" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M9 2v2.5"/><path d="M15 2v2.5"/><path d="M9 19.5V22"/><path d="M15 19.5V22"/><path d="M2 9h2.5"/><path d="M2 15h2.5"/><path d="M19.5 9H22"/><path d="M19.5 15H22"/>',
    "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/><path d="M3.5 12h3.5l1.5-3 3 6 1.5-3h3.5"/>',
    "palette": '<circle cx="13.5" cy="6.5" r="1"/><circle cx="17.5" cy="10.5" r="1"/><circle cx="8.5" cy="7.5" r="1"/><circle cx="6.5" cy="12.5" r="1"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.9 0 1.7-.8 1.7-1.7 0-.4-.2-.8-.4-1.1-.3-.3-.4-.7-.4-1.1a1.6 1.6 0 0 1 1.6-1.7h2c3.1 0 5.6-2.5 5.6-5.6C22 6 17.5 2 12 2z"/>',
    "external": '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    "handshake": '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.9-3.9a3 3 0 0 0-4.2 0l-.9.9a1 1 0 1 1-3-3l2.8-2.8a5.8 5.8 0 0 1 7.1-.9l.5.3a2 2 0 0 0 1.4.3L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
    "ban": '<circle cx="12" cy="12" r="9.5"/><path d="m5.3 5.3 13.4 13.4"/>',
    "scale": '<path d="M12 3v18"/><path d="M7 21h10"/><path d="M4 7h16"/><path d="m4 7-2.5 6a3 3 0 0 0 5 0z"/><path d="m20 7-2.5 6a3 3 0 0 0 5 0z"/>',
    "clipboard": '<rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    "puzzle": '<path d="M15.4 2.6a2.2 2.2 0 0 0-3.1 0L10 4.9a2 2 0 0 1-2.8 0 1.9 1.9 0 0 0-2.7 2.7 2 2 0 0 1 0 2.8l-2.3 2.3a2.2 2.2 0 0 0 0 3.1l1.6 1.6c.5.5 1.2.5 1.6 0a2.4 2.4 0 1 1 3.4 3.4c-.5.5-.5 1.2 0 1.6l1.6 1.6a2.2 2.2 0 0 0 3.1 0l2.3-2.3a2 2 0 0 1 2.8 0 1.9 1.9 0 0 0 2.7-2.7 2 2 0 0 1 0-2.8l2.3-2.3a2.2 2.2 0 0 0 0-3.1z"/>',
    "star": '<path d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5-4.8-4.6 6.6-.9z"/>',
    "starf": '<path d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5-4.8-4.6 6.6-.9z"/>',
    "sparkle": '<path d="M12 3 10.1 8.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3z"/>',
    "refresh": '<path d="M21 12a9 9 0 1 1-2.6-6.4L21 8"/><path d="M21 3v5h-5"/>',
    "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/><path d="M6 15h4"/>',
    "quote": '<path d="M7 7h4v5c0 3-1.5 5-4 6"/><path d="M15 7h4v5c0 3-1.5 5-4 6"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
}

SKP_PAGES = {
    "researchers": {"first": "s2026070819b61feb68722", "first_w": ["w20260708ca4f0043e3107", "w20260708f4d32e90d2468", "w202607087bbf6a47b1f56"],
                    "hide_s": ["s202607087e57ed0eed9c3", "s20260708bad59358abc39", "s202607088385a9813368e"]},
    "degree-thesis": {"first": "s202607083b0dbae25f133", "first_w": ["w20260708efd61b803918f", "w202607082ebfe82a8ceed", "w202607086c82891adafde"],
                      "hide_s": ["s20260708fa3d43741f542", "s202607084d70224dd28fc"]},
    "ai-ethics": {"first": "s20260818c29a26fc77c9b", "first_w": ["w2026081813261b3d30bb8", "w202608187a110627e5119", "w202608183a72e94dffb9a"],
                  "hide_s": ["s20260814f59dc7c5538ce", "s202608144eab46cd01117"]},
    "thesis-writing": {"first": "s20260708baa0d98ffec2a", "first_w": ["w20260708a5e50a5b7e38b", "w202607086c048d01a5437", "w2026070895fd7813ec71c"],
                       "hide_s": ["s20260708c0a53c2ae5376"]},
    "ai-similarity": {"first": "s2026070809d37e8cfc690", "first_w": ["w20260708d683f7b6fed01", "w20260708d4791da4cc260", "w20260708c0478e9877c50"],
                      "hide_s": ["s20260708c246e5bc3f3d3"]},
    "rnd-consulting": {"first": "s2026070854bf5bd61fafc", "first_w": ["w20260708dcf3206a6e160", "w20260708198c41d9c804a", "w202607083a6913e46963d"],
                       "hide_s": ["s20260708dfc1adf52dd17"]},
    "reviews": {"first": "s20260708e6feeafa329f2", "first_w": ["w2026070832172f8bcf689", "w202607084e558c1212915", "w2026070890ee26f19e70b"],
                "hide_s": ["s20260708e9085b48fecef"]},
    # 2026.11.27 22:45 '여기도 좀 잘 바꿔봐'. 둘째 칸(s2026070870b8543218885)은 지우지 않고 thesis-consulting.css 에서 폼 · 자주 묻는 질문만 남겨 모양을 바꿈
    "thesis-consulting": {"first": "s20260708a3c65e18cbed6", "first_w": ["w2026070830cf2f3f95856", "w202607086a8723a2ab49e", "w2026070864246139d0abc"],
                          "hide_s": []},
    # 2026.11.28 08:49 '여기도 개선'. 둘째 칸은 지우지 않고 예전 글 · 여백 위젯만 숨김, 쪽 CSS 코드 위젯 두 개는 그대로, 상담 신청 폼은 모양만(consult_form.css)
    "gov-rnd": {"first": "s20260708b570b07a8b534", "first_w": ["w202607080dd5b7573d901", "w20260708630992ef50338", "w202607081bbec5dfdef5c"],
                "hide_s": [], "extra": ["consult"],
                "sec2": {"id": "s20260708a17ff96bf1fde", "form": "w202607083ca2b609b5032",
                         "hide_w": ["w202607085e289b551bacc", "w202607086e15707e2a42a", "w20260708b6facb4556487", "w202607084f0813f75e38c",
                                    "w20260708b9212987e64c7", "w202607087dca341b2daff", "w202607081dab6d09535b6"]}},
    "industry-cooperation": {"first": "s2026070852a296be74d6e", "first_w": ["w202607082bad1e2ca90a4", "w20260708bdfaeb9587159", "w202607085a01229af5684"],
                             "hide_s": [], "extra": ["consult"],
                             "sec2": {"id": "s20260708ca695d0dfc5be", "form": "w20260708cc269b2b182d6",
                                      "hide_w": ["w202607084b824e852afb6", "w20260708d5ee1e689b087", "w20260708a95bbfbcc7556", "w20260708463afa4f94d74",
                                                 "w20260708bec2e94a8b964", "w202607089823e6019838f", "w20260708536b8c6361ac9"]}},
}


def skp_sec2_css(sec):
    """둘째 아임웹 칸: 예전 위젯 숨김 + 상담 신청 폼 모양(consult_form.css 의 #SEC2 · #FORM 을 실제 ID 로)"""
    css = open(os.path.join(SRC, "skp", "consult_form.css"), encoding="utf-8").read()
    css = css.replace("#SEC2", "#" + sec["id"]).replace("#FORM", "#" + sec["form"])
    return css + "%s { display: none; }\n" % ", ".join("#" + w for w in sec["hide_w"])


def skp_faq_ld(html):
    """쪽 안의 자주 묻는 질문(details.skp-faq__q)을 그대로 FAQPage 구조화 데이터로. 화면 글과 같게 유지"""
    import html as _h
    items = []
    for m in re.finditer(r'<details class="skp-faq__q"[^>]*>\s*<summary><span>Q</span>(.*?)</summary>\s*<div class="skp-faq__a">(.*?)</div>\s*</details>', html, re.S):
        q = _h.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        a = _h.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(2)))).strip()
        items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    assert items, "자주 묻는 질문이 없음"
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items}
    return '<script type="application/ld+json">%s</script>' % json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def skp_icons(html):
    def rep(m):
        name = m.group(1)
        assert name in SKP_ICONS, name
        return '<svg class="skp-ico" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % SKP_ICONS[name]
    return re.sub(r"\{\{i:([a-z0-9-]+)\}\}", rep, html)


def skp_host_css(cfg):
    f = cfg["first"]
    out = ["/* 이 페이지 예전 칸: 지우지 않고 숨김. 첫 칸은 새 코드 위젯을 담는 자리로만 씀 */",
           "#%s { padding: 0; background: transparent; min-height: 0; }" % f,
           "#%s > .section_bg, #%s > .section_bg_color { display: none; }" % (f, f),
           "%s { display: none; }" % ", ".join("#" + w for w in cfg["first_w"])]
    if cfg.get("hide_s"):
        out.append("%s { display: none; }" % ", ".join("#" + s for s in cfg["hide_s"]))
    return "\n".join(out) + "\n"


def skp_js(text):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = "\n".join(l.strip() for l in text.split("\n") if l.strip())
    assert "//" not in text, "아임웹이 주석으로 볼 수 있는 // 이 스크립트에 있음"
    return text


def build_skp():
    d = os.path.join(SRC, "skp")
    base = open(os.path.join(d, "base.css"), encoding="utf-8").read() + "\n" + open(os.path.join(d, "parts.css"), encoding="utf-8").read()
    bjs = open(os.path.join(d, "base.js"), encoding="utf-8").read()
    sizes = {}
    for page, cfg in SKP_PAGES.items():
        css = base + "\n" + skp_host_css(cfg)
        for ex in cfg.get("extra", []):
            css += "\n" + open(os.path.join(d, ex + ".css"), encoding="utf-8").read()
        if cfg.get("sec2"):
            css += "\n" + skp_sec2_css(cfg["sec2"])
        pc = os.path.join(d, page + ".css")
        if os.path.exists(pc):
            css += "\n" + open(pc, encoding="utf-8").read()
        css = minify(importantize(css))
        raw = open(os.path.join(d, page + ".html"), encoding="utf-8").read()
        if "{{faqld}}" in raw:
            raw = raw.replace("{{faqld}}", skp_faq_ld(raw))
        html = compact_html(skp_icons(raw))
        js = bjs
        for ex in cfg.get("extra", []):
            pe = os.path.join(d, ex + ".js")
            if os.path.exists(pe):
                js += "\n" + open(pe, encoding="utf-8").read()
        pj = os.path.join(d, page + ".js")
        if os.path.exists(pj):
            js += "\n" + open(pj, encoding="utf-8").read()
        js = skp_js(js)
        code = "%s\n<style>\n%s\n</style>\n%s\n<script>\n%s\n</script>" % (FONT_LINK, css, html, js)
        open(os.path.join(DIST, "skp_%s_widget.html" % page), "w", encoding="utf-8").write(code)
        open(os.path.join(DIST, "preview_skp_%s.html" % page), "w", encoding="utf-8").write(page_preview("%s preview" % page, code))
        sizes[page] = len(code)
    return sizes


def build_humanizer():
    p = os.path.join(SRC, "humanizer.css")
    if not os.path.exists(p):
        return 0
    base = open(os.path.join(SRC, "detector.css"), encoding="utf-8").read()
    base = base[:base.index("/* 2026.11.26 아래 차별점 칸")]  # 첫 화면 판(.ccd)만 함께 씀
    css = minify(drop_rules(importantize(base + "\n" + open(p, encoding="utf-8").read()), DET_ONLY))
    html = compact_html(open(os.path.join(SRC, "humanizer.html"), encoding="utf-8").read())
    code = "%s\n<style>\n%s\n</style>\n%s" % (FONT_LINK, css, html)
    open(os.path.join(DIST, "ai-humanizer_widget.html"), "w", encoding="utf-8").write(code)
    open(os.path.join(DIST, "preview_humanizer.html"), "w", encoding="utf-8").write(page_preview("ai-humanizer preview", code))
    return len(code)


# ── 2026.11.28 카피클린 무료 검사(AIMarker 엔진) 데모 두 쪽 ──
# 대표: '아직 배포해서 적용시키지는 말고 데모로 내가 먼저 테스트 · 지금의 사이트 상태는 유지한 채 개선된 버전의 사이트 2개 페이지를 만들어서 보여줘'
# 데모는 copycheck.skkc.co.kr/demo/skkc/ (검색 제외). 카피체크 주소는 서버가 이미 허용하는 곳이라 서버를 바꾸지 않고 실제 엔진으로 검사됨
KC_DEMO_API = "https://script.google.com/macros/s/AKfycbz3qUbNNd_21wHvi6EGHAz1_lrRJ7LAzzIYlIeg4U0bm8m-ioqHLPJV1UzatPmpOfkOFg/exec"
KC_CHAT_KEY = "c35b386f-d5db-4309-9a8b-18dd319b323d"   # skkc.co.kr 쪽에 이미 공개돼 있는 채널톡 플러그인 키
KC_FAQ = [   # 2026.11.30 자동 개선 판(대표: '설명은 구구절절 적지 말 것'). 11.28 상담 견적 판은 git 기록에
    ("무료 검사는 정말 무료인가요?", "네. 회원가입 없이 파일을 올리면 바로 검사해요."),
    ("결제하면 어떻게 진행되나요?", "결제한 창에서 문서 개선이 자동으로 시작돼요. 끝나면 같은 형식의 파일과 AI 작성률 검사 결과확인서(PDF)를 화면에서 받고, 주문서에 적은 이메일로도 받아요."),
    ("얼마나 걸리나요?", "분량에 따라 몇 분 걸려요. 창을 닫아도 결제 완료 안내 메일의 단추로 이어서 받을 수 있어요."),
    ("어떤 파일을 올릴 수 있나요?", "한글(HWP · HWPX), 워드(DOCX), PDF, 텍스트 파일이에요. 문서 1건은 20만 자(A4 약 160쪽)까지예요."),
    ("내용이 바뀌지는 않나요?", "뜻은 그대로 두고 문장 표현만 다듬어요. 숫자 · 인용 · 고유명사는 받은 뒤 원문과 한 번 대조해 주세요."),
    ("AI 작성률이 얼마나 내려가나요?", "글마다 달라요. 개선 전후 AI 작성률을 함께 보여 드리며, 특정 수치를 보장하지는 않아요."),
    ("올린 문서가 저장되나요?", "아니요. 파일은 이 브라우저 안에서 글만 꺼내고, 서버는 검사와 개선에만 사용한 뒤 저장하지 않아요."),
    ("다른 검사기와 결과가 같나요?", "검사기마다 기준이 달라 수치가 다를 수 있어요. 제출처가 사용하는 검사기 기준으로도 확인해 주세요."),
    ("AI 사용 규정이 있는 곳에 내도 되나요?", "제출처(학교 · 기관)의 생성형 AI 사용 규정을 먼저 확인해 주세요. 카피클린은 이미 쓴 글의 표현을 다듬는 서비스예요."),
    ("사람이 직접 고쳐 주는 서비스도 있나요?", "전문 에디터가 직접 첨삭하는 프리미엄이 있어요. 별도 견적이며 채팅 상담에서 안내해요."),
]
KC_PRICE = 39000                          # 보이는 값(원). 아임웹 상품 251 의 값과 같아야 함
KC_BUY = "/shop_view/?idx=251&kc=1"       # 결제로 가는 주소. kc=1 이면 공통 코드가 상품 쪽을 건너뛰고 결제 화면을 엶
KC_JS = "kc2.js"                          # 2.0 스크립트는 새 이름으로 올림(예전 쪽이 읽는 assets/kc-check.js 는 그대로 두어, 위젯을 바꾸는 사이에도 예전 쪽이 깨지지 않게)
KC_CHAT_BOOT = ("(function(){var w=window;if(w.ChannelIO){return;}var ch=function(){ch.c(arguments);};ch.q=[];ch.c=function(args){ch.q.push(args);};w.ChannelIO=ch;"
                "function l(){if(w.ChannelIOInitialized){return;}w.ChannelIOInitialized=true;var s=document.createElement('script');s.type='text/javascript';s.async=true;"
                "s.src='https://cdn.channel.io/plugin/ch-plugin-web.js';var x=document.getElementsByTagName('script')[0];if(x.parentNode){x.parentNode.insertBefore(s,x);}}"
                "if(document.readyState==='complete'){l();}else{w.addEventListener('DOMContentLoaded',l);w.addEventListener('load',l);}})();"
                "ChannelIO('boot',{\"pluginKey\":\"%s\",\"language\":\"ko\"});") % KC_CHAT_KEY


def _kc_esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def kc_won():
    return format(KC_PRICE, ",") + "원"


KC_CHIP_DET = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><path d="M7 12h10"/></svg>AI 작성률 무료 검사'
# 2026.11.30 19:11 대표: 'AI 사용 여부 확인' · 'AI 유사도 개선' 두 메뉴를 'AI 작성률 무료 검사·개선' 하나로. 두 쪽 모두 같은 칩 · 같은 구성
KC_CHIP_ONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><path d="M7 12h10"/></svg>AI 작성률 무료 검사 · 정밀 개선'
KC_DESC_ONE = "파일만 올리면 바로 검사해요. 높게 나오면 결제 한 번으로 자동 개선해, <b>같은 형식의 파일</b>로 드려요."   # 19:1x 판(지금은 아래 쪽별 글)
# 2026.11.30 20:54 대표 변경 전후 표: 두 쪽 글을 조금씩 다르게(제목 · 설명 · 1단계 아래 글 · 아래 줄 둘째 · 검사 칸 이름표 · 결과 카드 · 자동 개선 칸 제목)
KC_TITLE_HUM = "AI 작성률은 무료로 검사하고,<br><em>정밀 개선으로 낮추세요.</em>"          # /ai-humanizer(메뉴가 가리키는 쪽)
KC_TITLE_DET = "AI 작성률은 무료로 검사하고,<br><em>정밀 개선으로 낮추세요.</em>"       # /ai-detector
KC_DESC_HUM = "문서 업로드 한 번으로 AI 작성률 검사부터 AI Pattern 정밀 개선까지. 원문의 핵심 내용을 유지하고 <b>기존 파일 형식 그대로</b> 결과물을 받아보세요."
KC_DESC_DET = "문서 업로드 한 번으로 AI 작성률을 무료로 확인하세요. 원문의 핵심 내용을 유지하면서 AI&nbsp;작성률을 정밀하게 낮추고, <b>기존 파일 형식 그대로</b> 받아보세요."
KC_PAGE = {
    "hum": {"S1": "문서 업로드 한 번으로", "F2": "다양한 문서 형식 지원", "BADGE": "무료 정밀 검사",
            "AUTO_T": "원문의 의미는 그대로,<br><em>AI 작성률은 정밀하게 낮추세요.</em>",
            "AUTO_D": "문장별 AI Pattern 정밀 분석을 기반으로 AI 작성률을 개선합니다. 원문의 핵심 내용과 기존 파일 형식을 유지한 개선 문서를 제공합니다.",
            "txt": {"done": "AI 작성률 정밀 분석이 완료되었습니다.", "go": "지금 문서 개선하기", "view": "상세 결과 보기", "again": "새 문서 검사"}},
    "det": {"S1": "AI 작성률 정밀 분석", "F2": "HWP · DOCX · PDF · TXT", "BADGE": "",   # 검사 칸 이름표는 그대로(회원가입 없이 · 무료)
            "AUTO_T": "원문의 의미는 그대로,<br><em>AI 작성률은 더 낮게.</em>",
            "AUTO_D": "AI Pattern을 정밀 분석하고 개선하여 원문의 핵심 내용과 파일 형식을 유지하면서 AI&nbsp;작성률을 낮춥니다.",
            "txt": {"unfit": "문장 개선 권장", "done": "AI 작성률 정밀 분석 완료", "go": "AI 작성률 정밀 개선 시작하기", "view": "상세 결과 보기", "again": "새 문서 검사"}},
}
# 문서 종류(대표 20:54 '학술 전용 서비스처럼 보임 → 분야와 목적에 관계없이'): (그림, 이름, 아래 글)
KC_DOC_MEGA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/></svg>'
KC_DOC_PEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>'
KC_DOCS = [("file", "대학·교육 문서", "대학·대학원 과제·보고서·교육자료"), ("cap", "논문·학술 문서", "학위논문·학술논문·연구보고서"),   # 2026.12.03 대표 표
           ("brief", "업무·비즈니스 문서", "제안서·기획서·업무보고서"), ("user", "취업·입시 문서", "자기소개서·학업계획서·지원서"),
           ("mega", "마케팅·홍보 문서", "블로그·광고·홍보 콘텐츠"), ("bank", "기관·행정 문서", "공문서·안내문·행정자료"),
           ("tool", "기술·전문 문서", "기술보고서·매뉴얼·전문자료"), ("pen", "창작·일반 문서", "칼럼·에세이·원고"),
           ("plus", "기타 한국어 문서", "분야와 유형에 관계없이 이용 가능")]
KC_CHIP_HUM = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3Z"/></svg>AI 작성률 낮추기 · 휴머나이징'
# 서비스 이용 질문(휴머나이저 쪽 첫 묶음). 뒤 묶음(AI 작성률 · 휴머나이징 15개)은 예전 글에서 상담 · 전담 에디터 문장만 고침
KC_HUM_FAQ_A = list(KC_FAQ)   # 2026.11.30 19:1x 두 쪽을 합치며 10개 모두(예전 휴머나이저 쪽은 7개)
KC_HUM_PATCH = [
    # 급한 까닭 · 문서 종류: 상담 단추 → 검사 칸으로
    ('<div class="cch-center"><a class="cch-btn cch-btn--white" href="https://skcdesk.channel.io/home" target="_blank" rel="noopener"><span>AI 작성률 개선하기</span>',
     '<div class="cch-center"><a class="cch-btn cch-btn--white" href="#kcCheck"><span>내 문서 AI 작성률 무료 검사하기</span>'),
    ('<span class="cch-eb">DOCUMENTS</span>', '<span class="cch-eb">SUPPORTED DOCUMENTS</span>'),
    ('<h2 class="cch-h2">과제부터 사업계획서까지,<br><em>문서 종류 제한 없이</em> 맡기세요</h2>', '<h2 class="cch-h2">분야와 목적을 가리지 않는<br><em>한국어 특화 AI 작성률 검사·개선</em></h2>'),
    ('<p class="cch-sub">문서의 의미는 그대로 유지하면서, AI 작성률 리스크는 개선합니다.</p>', '<p class="cch-sub">한국어에 특화된 AI Pattern 정밀 분석 기술을 기반으로 다양한 유형의 문서에 대한 AI 작성률 검사·개선 서비스를 제공합니다.</p>'),
    ('<div class="cch-band__txt"><b>AI 작성률, 지금 바로 개선하세요</b><span>전담 에디터 검토 · 의미 보존 원칙 · 문서 종류 제한 없음</span></div>',
     '<div class="cch-band__txt"><b>파일만 올리면 바로 시작해요</b><span>한글 · 워드 · PDF · 텍스트 · 문서 1건 {{PRICE}}</span></div>'),
    ('<a class="cch-btn cch-btn--white" href="https://skcdesk.channel.io/home" target="_blank" rel="noopener"><span>개선 서비스 신청하기</span>',
     '<a class="cch-btn cch-btn--white" href="#kcCheck"><span>무료로 검사하기</span>'),
    # 가이드: 비교 표를 자동 개선 · 프리미엄으로
    ('<h3 class="cch-h3">국내 휴머나이징 서비스 비교<small>자동 휴머나이징과 전문 에디터, 무엇이 다를까요?</small></h3>',
     '<h3 class="cch-h3">카피클린 자동 개선과 프리미엄<small>대부분은 자동 개선으로 끝나고, 사람이 직접 고치는 프리미엄은 따로 있어요</small></h3>'),
    ('aria-label="자동 휴머나이징과 카피클린 전문 에디터 비교"', 'aria-label="카피클린 자동 개선과 프리미엄 비교"'),
    ('<span role="columnheader">자동 휴머나이징<small>AI 휴머나이저</small></span><span role="columnheader" class="is-us">카피클린 전문 에디터<small>AI 작성률 개선</small></span>',
     '<span role="columnheader" class="is-us">카피클린 자동 개선<small>AI 휴머나이저</small></span><span role="columnheader">프리미엄<small>전문 에디터 직접 첨삭</small></span>'),
    ('<span role="cell" data-k="자동 휴머나이징">프로그램이 글 전체를 한 번에 바꿉니다</span><span role="cell" class="is-us" data-k="카피클린 전문 에디터">에디터가 문서를 읽고 문장마다 직접 다듬습니다</span>',
     '<span role="cell" class="is-us" data-k="자동 개선">문서 전체의 AI 패턴을 개선하여 AI 작성률을 낮춥니다</span><span role="cell" data-k="프리미엄">에디터가 문서를 읽고 문장마다 직접 다듬습니다</span>'),
    ('<b role="rowheader">뜻 · 전문 용어</b><span role="cell" data-k="자동 휴머나이징">뜻이 바뀌거나 용어가 어색해질 수 있어 다시 읽어 봐야 합니다</span><span role="cell" class="is-us" data-k="카피클린 전문 에디터">원문의 의미 · 논지 · 데이터와 전공 용어를 지킵니다</span>',
     '<b role="rowheader">걸리는 시간</b><span role="cell" class="is-us" data-k="자동 개선">결제 후 몇 분</span><span role="cell" data-k="프리미엄">분량에 따라 며칠</span>'),
    ('<b role="rowheader">결과 확인</b><span role="cell" data-k="자동 휴머나이징">바뀐 글을 직접 다시 검사해야 합니다</span><span role="cell" class="is-us" data-k="카피클린 전문 에디터">개선 뒤 AI 작성률을 다시 검사해 함께 전달합니다</span>',
     '<b role="rowheader">받는 것</b><span role="cell" class="is-us" data-k="자동 개선">같은 형식의 파일과 AI 작성률 검사 결과확인서(PDF)</span><span role="cell" data-k="프리미엄">에디터가 다듬은 문서</span>'),
    ('<b role="rowheader">속도 · 비용</b><span role="cell" data-k="자동 휴머나이징">빠르고 비용이 낮은 편입니다</span><span role="cell" class="is-us" data-k="카피클린 전문 에디터">분량 · 개선 구간 · 마감일에 맞춘 맞춤 견적</span>',
     '<b role="rowheader">비용</b><span role="cell" class="is-us" data-k="자동 개선">문서 1건 {{PRICE}}</span><span role="cell" data-k="프리미엄">별도 견적</span>'),
    ('<b role="rowheader">알맞은 글</b><span role="cell" data-k="자동 휴머나이징">짧은 글을 빠르게 바꿔 볼 때</span><span role="cell" class="is-us" data-k="카피클린 전문 에디터">논문 · 과제 · 자기소개서처럼 뜻과 완성도가 중요한 글</span>',
     '<b role="rowheader">알맞은 때</b><span role="cell" class="is-us" data-k="자동 개선">제출이 급하고 문서의 AI 작성률을 통째로 낮추고 싶을 때</span><span role="cell" data-k="프리미엄">문장 하나하나 사람 손으로 다듬고 싶을 때</span>'),
    ('전담 에디터가 한국어 문서를 직접 다듬는 전문 에디터 문장 개선 서비스로, 개선 뒤 AI 작성률을 다시 확인해 함께 전달합니다.',
     '무료 검사로 먼저 확인하고, 결제하면 문서를 자동으로 개선해 같은 형식의 파일로 드립니다.'),
    ('<li><b>04</b><span>비용과 일정을 미리 분명하게 알려 주는지</span></li>', '<li><b>04</b><span>비용을 미리 분명하게 알려 주는지</span></li>'),
    # 자주 묻는 질문: 머리 · 뒤 묶음의 상담 문장
    ('서비스 이용 방법과 AI 작성률 · 휴머나이징에 대해 많이 묻는 질문을 모았습니다. 더 궁금한 점은 1:1 채팅 상담으로 편하게 물어보세요.</p>\n        <a class="cch-more" href="https://skcdesk.channel.io/home" target="_blank" rel="noopener">채팅 상담 열기<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg></a>',
     '서비스 이용 방법과 AI 작성률 · 휴머나이징에 대해 많이 묻는 질문을 모았습니다.</p>'),
    ('직접 하기 어렵거나 시간이 부족하다면 전담 에디터에게 맡겨 뜻은 그대로 두고 문장만 다듬을 수 있습니다.', '시간이 부족하다면 카피클린 자동 개선으로 문서를 통째로 다듬을 수 있습니다.'),
    ('카피클린은 전담 에디터가 문서를 직접 다듬고 개선 뒤 AI 작성률을 다시 확인해 전달합니다.', '카피클린은 무료 검사 뒤 문서를 자동으로 개선하고, 개선 전후 AI 작성률을 함께 보여 줍니다.'),
    ('<a href="/ai-detector">카피클린 AI 사용 여부 확인</a>으로 문장별 AI 작성률과 표절률을 함께 받아 볼 수 있습니다.', '<a href="#kcCheck">카피클린 AI 작성률 무료 검사</a>로 AI 작성률과 판정을 바로 확인할 수 있습니다.'),
    ('네. 카피클린은 전담 에디터가 한국어 문서를 직접 다듬습니다. 우리말의 문장 짜임과 높임 표현, 전공 용어를 살려 어색한 번역투 없이 자연스럽게 고칩니다.',
     '네. 카피클린 자동 개선은 한국어 문서에 맞춘 엔진으로 문장을 다듬습니다. 숫자 · 인용 · 고유명사는 받은 뒤 원문과 한 번 대조해 주세요.'),
    ('문서 분량, AI 작성률이 높게 나온 구간, 희망 마감일에 따라 달라집니다. 1:1 채팅 상담으로 문서를 보내 주시면 맞춤 비용과 예상 일정을 먼저 안내드리고, 확인하신 뒤에 진행합니다.',
     '문서 1건(20만 자까지) {{PRICE}}입니다. 무료 검사 결과 화면에서 결제하면 자동으로 시작됩니다. 전문 에디터가 직접 첨삭하는 프리미엄은 별도 견적입니다.'),
    ('자동 방식은 빠르고 비용이 낮은 대신 결과를 직접 확인해야 하고, 전문 에디터 방식은 시간이 조금 더 걸리지만 뜻과 전문 용어를 지키며 개선 뒤 다시 검사해 줍니다.',
     '자동 방식은 빠르고 비용이 낮고, 사람이 직접 다듬는 방식은 시간과 비용이 더 듭니다. 카피클린은 자동 개선을 기본으로 하고, 전문 에디터 첨삭은 프리미엄으로 따로 안내합니다.'),
    ('자동 휴머나이징은 짧은 글을 빠르게 바꿔 볼 때 편리합니다. 전문 에디터는 문서 전체의 흐름과 논지를 읽고 AI 작성률이 높게 나온 문장을 하나씩 다듬기 때문에, 논문 AI 작성률 낮추기처럼 뜻과 완성도가 중요한 글에 알맞습니다. 카피클린은 개선 뒤 AI 작성률을 다시 확인해 함께 전달합니다.',
     '자동 휴머나이징은 문서를 통째로 몇 분 안에 다듬습니다. 전문 에디터는 문서를 읽고 문장을 하나씩 손으로 다듬어 시간이 더 걸립니다. 카피클린은 자동 개선 뒤 개선 전후 AI 작성률을 함께 보여 주고, 전문 에디터 첨삭은 프리미엄으로 따로 안내합니다.'),
    # 마지막 권유
    ('<p class="cch-final__lead">전담 에디터가 문서를 직접 확인하고 맞춤형 개선 비용과 일정을 안내해드립니다.</p>', '<p class="cch-final__lead">무료로 검사하고, 높게 나오면 그 자리에서 바로 낮추세요.</p>'),
    ('<a class="cch-btn cch-btn--white cch-btn--lg" href="https://skcdesk.channel.io/home" target="_blank" rel="noopener"><span>AI 작성률 개선하기</span>', '<a class="cch-btn cch-btn--white cch-btn--lg" href="#kcCheck"><span>무료로 검사하기</span>'),
    ('<small class="cch-final__note">문서 확인 후 맞춤 견적 · 예상 일정 안내</small>', '<small class="cch-final__note">문서 1건 {{PRICE}} · 회원가입 없이</small>'),
    ('<a class="cch-final__sub" href="/ai-detector">아직 검사 전이라면, AI 작성률 검사부터 받아보세요<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg></a>',
     '<a class="kcp-final__prem" style="display:inline-block" href="https://skcdesk.channel.io/home" target="_blank" rel="noopener" data-kc-chat="prem">전문 에디터 직접 첨삭 · 프리미엄(별도 견적)</a>'),
    # 2026.12.03 11:15 대표 표: 왜 지금 · 가이드
    ('<em>AI 작성률 관리</em>가 필요합니다', '<em>문서 검증</em>은 이제 필수입니다.'),
    ('대학 과제부터 자기소개서까지, AI 사용 여부가 평가 과정에서 확인되는 사례가 늘어나고 있습니다.', '논문, 대학 과제, 자기소개서, 각종 보고서까지. AI 탐지 시스템이 실제 평가 과정에서 활용되고 있습니다.'),
    ('과제에서 AI 사용이 확인된 학생들이 받은 학점입니다. 한 대학 전공과목에서 학생 62명 가운데 36명이 해당됐습니다.', 'AI 사용이 확인된 학생들에게 D학점이 부여된 사례입니다. 한 대학 전공과목에서 학생 62명 중 36명이 해당됐습니다.'),
    ('한 채용 서비스에 낸 자기소개서 가운데 AI 작성이 의심된 서류의 비율입니다. 1년 전 48.5%에서 크게 늘었습니다.', '채용 서비스에 제출된 자기소개서 중 AI 작성 의심 문서로 분류된 비율입니다. 전년 48.5%에서 64.4%로 증가했습니다.'),
    ('교수자가 AI 검사에 넣은 과제 문서가 1년 사이 늘어난 비율입니다. 한 달에만 57만 7천 건이 검사됐습니다.', '교수자의 AI 탐지 검사 문서량이 전년 대비 75.9% 증가했습니다. 한 달 동안 57만 7천 건의 문서가 검사됐습니다.'),
    ('AI 작성률 낮추기,<br><em>이것부터 알아두세요</em>', 'AI 작성률 낮추기,<br><em>AI Pattern 분석부터 시작하세요.</em>'),
    ('AI 작성률 낮추기, GPT킬러 낮추기, GPT 작성률 낮추기, AI 유사도 낮추기, AI 탐지율 낮추기, AI 표절률 낮추기는 부르는 이름만 다를 뿐 같은 고민입니다. 검사 도구가 생성형 AI가 쓴 글 같다고 본 문장을 찾아, 뜻은 그대로 두고 사람이 쓴 글처럼 자연스럽게 다듬는 일입니다.',
     'AI 작성률 낮추기, GPT킬러 낮추기, GPT 작성률 낮추기, AI 유사도 낮추기 등 AI 탐지 결과에 대한 관심이 높아지고 있습니다. 카피클린은 한국어 특화 AI Pattern 분석 기술을 기반으로 문서의 AI 작성률 검사와 정밀 개선 서비스를 제공합니다.'),
    ('<h3>AI 작성률이 높게 나오는 이유</h3>', '<h3>AI 작성률이 높게 측정되는 이유</h3>'),
    ('<h3>휴머나이징 · AI 휴머나이저란?</h3>', '<h3>AI 휴머나이징(Humanizing)이란?</h3>'),
    # 표현 통일 기준: 자동 개선 → 정밀 개선(비교 표 · 자주 묻는 질문)
    ('카피클린 자동 개선과 프리미엄<small>대부분은 자동 개선으로 끝나고', '카피클린 정밀 개선과 프리미엄<small>대부분은 정밀 개선으로 끝나고'),
    ('aria-label="카피클린 자동 개선과 프리미엄 비교"', 'aria-label="카피클린 정밀 개선과 프리미엄 비교"'),
    ('<span role="columnheader" class="is-us">카피클린 자동 개선<small>AI 휴머나이저</small></span>', '<span role="columnheader" class="is-us">카피클린 정밀 개선<small>AI 휴머나이저</small></span>'),
    ('문서 전체의 AI 패턴을 개선하여 AI 작성률을 낮춥니다</span>', '문서 전체의 AI Pattern을 정밀하게 개선하여 AI 작성률을 낮춥니다</span>'),
    ('시간이 부족하다면 카피클린 자동 개선으로 문서를 통째로 다듬을 수 있습니다.', '시간이 부족하다면 카피클린 정밀 개선으로 문서를 통째로 다듬을 수 있습니다.'),
    ('카피클린은 무료 검사 뒤 문서를 자동으로 개선하고, 개선 전후 AI 작성률을 함께 보여 줍니다.', '카피클린은 무료 검사 뒤 문서의 AI Pattern을 정밀하게 개선하고, 개선 전후 AI 작성률을 함께 보여 줍니다.'),
    ('네. 카피클린 자동 개선은 한국어 문서에 맞춘 엔진으로 문장을 다듬습니다.', '네. 카피클린 정밀 개선은 한국어 문서에 맞춘 엔진으로 문장을 다듬습니다.'),
    ('카피클린은 자동 개선을 기본으로 하고, 전문 에디터 첨삭은 프리미엄으로 따로 안내합니다.', '카피클린은 정밀 개선을 기본으로 하고, 전문 에디터 첨삭은 프리미엄으로 따로 안내합니다.'),
    ('카피클린은 자동 개선 뒤 개선 전후 AI 작성률을 함께 보여 주고', '카피클린은 정밀 개선 뒤 개선 전후 AI 작성률을 함께 보여 주고'),
    ('무료 검사로 먼저 확인하고, 결제하면 문서를 자동으로 개선해 같은 형식의 파일로 드립니다.', '무료 검사로 먼저 확인하고, 결제하면 문서의 AI Pattern을 정밀하게 개선해 같은 형식의 파일로 드립니다.'),
]


def kc_pages(tool, det_link="/ai-detector"):
    """2026.11.30 19:1x 통합 판('AI 작성률 무료 검사·개선'): 두 쪽이 같은 구성. 돌려줌 (det_html, hum_html, det_faq_ld, hum_faq_ld, tail_js, n_q)
    순서: 첫 화면(검사 칸) → 진행 4단계 → 실제 예시 → 결과 읽는 법 → 지금 필요한 까닭 → 문서 종류 → 가이드 → 믿는 까닭 → 자주 묻는 질문 → 마지막 권유
    두 쪽의 차이는 H1 한 줄뿐(검색에서 서로 겹치지 않게). 자주 묻는 질문 구조화 데이터는 /ai-humanizer 에만(같은 질문을 두 쪽에 표시하지 않게, det_faq_ld 는 빈 글)"""
    rd = lambda *p: open(os.path.join(SRC, *p), encoding="utf-8").read()
    src = rd("kc", "detector.html")
    blocks = dict(re.findall(r"<!--KC:(\w+)-->(.*?)<!--/KC:\1-->", src, flags=re.S))
    for k in ("hero", "next", "auto", "read", "trust", "final"):
        assert k in blocks, k
    won = kc_won()
    ld = lambda items: json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}, ensure_ascii=False)

    def fill(h, chip, title, desc, pg=None):
        pg = pg or {}
        t = tool
        if pg.get("BADGE"):
            assert t.count('<span class="kc-tool__tag">회원가입 없이 · 무료</span>') == 1
            t = t.replace('<span class="kc-tool__tag">회원가입 없이 · 무료</span>', '<span class="kc-tool__tag">%s</span>' % pg["BADGE"])
        for k, v in (("{{CHIP}}", chip), ("{{TITLE}}", title), ("{{DESC}}", desc), ("{{TOOL}}", t), ("{{PRICE}}", won),
                     ("{{S1}}", pg.get("S1", "")), ("{{F2}}", pg.get("F2", "")), ("{{AUTO_T}}", pg.get("AUTO_T", "")), ("{{AUTO_D}}", pg.get("AUTO_D", ""))):
            h = h.replace(k, v)
        return h

    old = rd("humanizer.html")
    sec = lambda cls: re.search(r'  <section class="cch-sec %s"[^>]*>.*?</section>\n' % re.escape(cls), old, flags=re.S).group(0)
    why, docs, guide, faqs = sec("cch-why"), sec("cch-docs"), sec("cch-guide"), sec("cch-faq")
    final = re.search(r'  <section class="cch-final">.*?</section>\n', old, flags=re.S).group(0)
    rel = re.search(r'  <p class="cch-rel">.*?</p>\n', old, flags=re.S).group(0)
    tail_js = re.findall(r"<script>\n\(function \(\) \{\n  var root = document\.querySelector\('\.cch'\);.*?</script>", old, flags=re.S)
    assert len(tail_js) == 1
    SEP = "\n<!--@@KCSEP@@-->\n"
    body = SEP.join([why, docs, guide, faqs, final + rel])
    for a, b in KC_HUM_PATCH:
        assert body.count(a) == 1, a[:70]
        body = body.replace(a, b)
    # 서비스 이용 묶음을 새 질문으로
    pa = re.search(r'(<div class="cch-tabp is-on" data-panel="a" role="tabpanel">\n)(.*?)(        </div>\n        <div class="cch-tabp" data-panel="b")', body, flags=re.S)
    new_a = "".join('        <details class="cch-qa"%s><summary><span class="q">Q</span>%s<span class="pm" aria-hidden="true"></span></summary><p>%s</p></details>\n' % (" open" if i == 0 else "", _kc_esc(q), _kc_esc(a)) for i, (q, a) in enumerate(KC_HUM_FAQ_A))
    body = body[:pa.start(2)] + new_a + body[pa.end(2):]
    assert body.count('data-tab="a">서비스 이용<span>6</span>') == 1
    body = body.replace('data-tab="a">서비스 이용<span>6</span>', 'data-tab="a">서비스 이용<span>%d</span>' % len(KC_HUM_FAQ_A))
    body = body.replace("{{PRICE}}", won)
    # 문서 종류 아홉 칸을 새 이름으로(그림은 예전 칸 것을 다시 쓰고, 마케팅 · 창작은 새 그림)
    ul = re.search(r'<ul class="cch-doclist">\n(.*?)      </ul>', body, flags=re.S)
    ics = re.findall(r'<span class="cch-doc__ic">(<svg.*?</svg>)</span>', ul.group(1), flags=re.S)
    assert len(ics) == 9, len(ics)
    IC = dict(zip(("file", "cap", "book", "user", "flask", "bank", "tool", "brief", "plus"), ics), mega=KC_DOC_MEGA, pen=KC_DOC_PEN)
    items = "".join('        <li class="cch-doc%s"><span class="cch-doc__ic">%s</span><div><b>%s</b><small>%s</small></div><em>%02d</em></li>\n'
                    % (" cch-doc--all" if i == len(KC_DOCS) - 1 else "", IC[ic], _kc_esc(t), _kc_esc(d), i + 1) for i, (ic, t, d) in enumerate(KC_DOCS))
    body = body[:ul.start(1)] + items + body[ul.end(1):]
    body = body.replace('data-k="자동 개선"', 'data-k="정밀 개선"')   # 2026.12.03 표현 통일: 휴대폰 표의 칸 이름표
    for bad in ("전담 에디터", "맞춤 견적", "1:1 채팅 상담", "1:1 상담"):
        assert bad not in body, bad
    why2, docs2, guide2, faq2, fin2 = body.split(SEP)
    plain = lambda k, pg=None: fill(blocks[k], "", "", "", pg)
    rest = lambda pg: ('\n<div class="cch">\n' + plain("next") + plain("auto", pg) + plain("read") + why2 + "\n" + docs2 + "\n" + guide2 + "\n" + plain("trust") + faq2 + "\n" + fin2 + "</div>\n")
    hum = fill(blocks["hero"], KC_CHIP_ONE, KC_TITLE_HUM, KC_DESC_HUM, KC_PAGE["hum"]) + rest(KC_PAGE["hum"])
    det = fill(blocks["hero"], KC_CHIP_ONE, KC_TITLE_DET, KC_DESC_DET, KC_PAGE["det"]) + rest(KC_PAGE["det"])
    for h in (hum, det):
        assert "{{" not in h, re.findall(r"\{\{\w+\}\}", h)
    # 구조화 데이터: 보이는 질문 그대로
    pairs = re.findall(r'<details class="cch-qa"[^>]*><summary><span class="q">Q</span>(.*?)<span class="pm" aria-hidden="true"></span></summary><p>(.*?)</p></details>', hum, flags=re.S)
    import html as H
    strip = lambda x: H.unescape(re.sub(r"<[^>]+>", "", x)).strip()
    hum_ld = ld([(strip(q), strip(a)) for q, a in pairs])
    if det_link != "/ai-detector":
        hum = hum.replace('href="/ai-detector"', 'href="%s"' % det_link)
        det = det.replace('href="/ai-detector"', 'href="%s"' % det_link)
    return det, hum, "", hum_ld, tail_js[0], len(pairs)


def build_kc_demo():
    """데모 두 쪽: docs/demo/skkc/ai-detector/ · ai-humanizer/ + kc-check.js (copycheck.skkc.co.kr/demo/skkc/, 검색 제외)
    2026.11.30 자동 개선 판: 실제 쪽과 같은 글 · 같은 스크립트. 결제 단추는 데모라 넘어가지 않고, ?kc=시험 코드 로 결제 뒤 흐름을 확인"""
    import hashlib
    rd = lambda *p: open(os.path.join(SRC, *p), encoding="utf-8").read()
    docs = os.path.join(os.path.dirname(os.path.dirname(HERE)), "docs", "demo", "skkc")
    os.makedirs(os.path.join(docs, "ai-detector"), exist_ok=True)
    os.makedirs(os.path.join(docs, "ai-humanizer"), exist_ok=True)
    js = rd("kc", "kc-check.js")
    open(os.path.join(docs, KC_JS), "w", encoding="utf-8", newline="").write(js)
    ver = hashlib.sha256(js.encode("utf-8")).hexdigest()[:8]
    dcss = rd("detector.css")
    base = drop_rules(importantize(dcss[:dcss.index("/* 2026.11.26 아래 차별점 칸")] + "\n" + rd("humanizer.css")), DET_ONLY)
    page_css = minify(base + "\n" + importantize(rd("kc", "kc.css") + "\n" + rd("kc", "page.css")))
    shell_css = minify(rd("kc", "shell.css"))
    tool = compact_html(rd("kc", "tool.html"))
    cfg_of = lambda key: json.dumps({"api": KC_API, "demo": True, "chatUrl": "https://skcdesk.channel.io/home", "humanizer": "../ai-humanizer/", "price": KC_PRICE, "buy": "", "txt": KC_PAGE[key]["txt"]}, ensure_ascii=False)
    shell = rd("kc", "shell.html")
    det, hum, det_ld, hum_ld, tail_js, n_q = kc_pages(tool, "../ai-detector/")

    def page(title, body, cur, tail=""):
        h = shell
        for k, v in (("{{TITLE}}", title), ("{{SHELL_CSS}}", shell_css), ("{{PAGE_CSS}}", page_css), ("{{BODY}}", body), ("{{CFG}}", cfg_of(cur)), ("{{V}}", ver),
                     ("{{CHAT}}", KC_CHAT_BOOT), ("{{TAIL}}", tail), ("{{CUR_DET}}", ' aria-current="page"' if cur == "det" else ""), ("{{CUR_HUM}}", ' aria-current="page"' if cur == "hum" else "")):
            h = h.replace(k, v)
        return h

    det_page = page("[데모] AI 작성률 무료 검사·개선 | 카피클린 · 성균관컨설팅", compact_html(det), "det", tail_js)
    open(os.path.join(docs, "ai-detector", "index.html"), "w", encoding="utf-8", newline="").write(det_page)
    hum_page = page("[데모] AI 작성률 무료 검사·개선 | 카피클린 · 성균관컨설팅", compact_html(hum), "hum", '<script type="application/ld+json">%s</script>\n%s' % (hum_ld, tail_js))
    open(os.path.join(docs, "ai-humanizer", "index.html"), "w", encoding="utf-8", newline="").write(hum_page)
    idx = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">'
           '<title>카피클린 데모</title><meta http-equiv="refresh" content="0; url=ai-detector/"></head><body><a href="ai-detector/">/ai-detector 데모</a> · <a href="ai-humanizer/">/ai-humanizer 데모</a></body></html>')
    open(os.path.join(docs, "index.html"), "w", encoding="utf-8", newline="").write(idx)
    return {"det": len(det_page), "hum": len(hum_page), "js": len(js), "ver": ver, "hum_q": n_q}


# ── 2026.11.28 12:54 대표 '응 그렇게 잘 배포해줘': 카피클린 /ai-detector · /ai-humanizer 실제 쪽(아임웹 코드 위젯) ──
# 서버: AIMarker 서버에 KC서버.gs 1.0.0(skkc.co.kr · www.skkc.co.kr 는 무료 검사만 허용)을 더하고 '카피클린 무료 검사' 배포를 따로 만듦(버전 63).
#       AIMarker · 형제 사이트 여섯 배포는 버전 56 그대로. KO-1126 묶음 25개가 지금 배포(56)와 새 배포(63)에서 한 글자도 같음(13:07~13:16)
# 쪽: 우리 코드 위젯 두 개의 내용을 새 판으로 바꿈(예전 코드는 backup/ 에 그대로). 아임웹 기본 칸은 지우지 않고 CSS 로 숨김
KC_API = "https://script.google.com/macros/s/AKfycbyxjGaM4T0uijCQtR6RHHfxTvkzdex1aYvqaq3pRy_Xlc2NvPojXdsgoAmrw-3GkURYnw/exec"
KC_CDN = "https://copycheck.skkc.co.kr/"   # kc-check.js · textin.js · 글 꺼내기 도구(pdf.js 등)를 두는 곳(GitHub Pages, CORS 허용)
# /ai-detector 에서 숨기는 아임웹 칸(지우지 않음): 첫 섹션의 여백 4 · 그림 지도 1, 아래 섹션 5(소개 · 그림 · 4단계 · 아래 칸 · 자주 묻는 질문)
KC_DET_HIDE = ("#w20260708e7e68f743ba69", "#w202607084db2c0069012f", "#w202607084bce09761819d", "#w20260708dfda217c71dd4", "#w20260708f65ac2c3bf849",
               "#s20260708fe0ddbaafbfaa", "#s20260708678cf93bb3858", "#s20260708f9953ca307aa5", "#s202607082cb706dd1f142", "#s20260708718612b8f8ed5")


def build_kc_prod():
    """실제 쪽(아임웹 코드 위젯 두 개)에 넣을 코드. 2026.11.30 자동 개선 판: 두 쪽이 같은 검사 칸 · 같은 결제 흐름(결제 뒤 화면은 /ai-humanizer)"""
    import hashlib
    import html as H
    rd = lambda *p: open(os.path.join(SRC, *p), encoding="utf-8").read()
    repo = os.path.dirname(os.path.dirname(HERE))
    js = rd("kc", "kc-check.js")
    open(os.path.join(repo, "docs", "assets", KC_JS), "w", encoding="utf-8", newline="").write(js)
    open(os.path.join(repo, "docs", "demo", "skkc", KC_JS), "w", encoding="utf-8", newline="").write(js)
    ver = hashlib.sha256(js.encode("utf-8")).hexdigest()[:8]
    tver = hashlib.sha256(open(os.path.join(repo, "docs", "assets", "textin.js"), "rb").read()).hexdigest()[:8]
    dcss = rd("detector.css")
    base = drop_rules(importantize(dcss[:dcss.index("/* 2026.11.26 아래 차별점 칸")] + "\n" + rd("humanizer.css")), DET_ONLY)
    raw_css = base + "\n" + importantize(rd("kc", "kc.css") + "\n" + rd("kc", "page.css"))
    tool = compact_html(rd("kc", "tool.html"))
    cfg_of = lambda key: json.dumps({"api": KC_API, "demo": False, "chatUrl": "https://skcdesk.channel.io/home", "humanizer": "/ai-humanizer", "root": KC_CDN, "textin": KC_CDN + "assets/textin.js?v=" + tver,
                                     "price": KC_PRICE, "buy": KC_BUY, "txt": KC_PAGE[key]["txt"]}, ensure_ascii=False)
    cfg_el_of = lambda key: '<div hidden data-kc-cfg="%s"></div>' % H.escape(cfg_of(key), quote=True)
    script = '<script src="%sassets/%s?v=%s"></script>' % (KC_CDN, KC_JS, ver)
    hide = ",".join(KC_DET_HIDE) + "{display:none !important}"
    det, hum, det_ld, hum_ld, tail_js, n_q = kc_pages(tool)

    det_html = compact_html(det)
    det_css = minify(prune_unused(raw_css, html_classes(det_html), js + det_html))   # 쪽에 없는 class 규칙은 뺌
    det_code = '%s\n<style>\n%s\n%s\n</style>\n%s%s\n%s\n%s' % (FONT_LINK, det_css, hide, cfg_el_of("det"), det_html, tail_js, script)   # 2026.11.30 19:1x 통합 판: 구조화 데이터는 /ai-humanizer 에만
    open(os.path.join(DIST, "kc_ai-detector_widget.html"), "w", encoding="utf-8").write(det_code)

    hum_html = compact_html(hum)
    hum_css = minify(prune_unused(raw_css, html_classes(hum_html), js + hum_html))
    hum_code = '%s\n<style>\n%s\n</style>\n%s%s<script type="application/ld+json">%s</script>\n%s\n%s' % (FONT_LINK, hum_css, cfg_el_of("hum"), hum_html, hum_ld, tail_js, script)
    open(os.path.join(DIST, "kc_ai-humanizer_widget.html"), "w", encoding="utf-8").write(hum_code)
    open(os.path.join(DIST, "preview_kc_detector.html"), "w", encoding="utf-8").write(page_preview("kc ai-detector preview", det_code))
    open(os.path.join(DIST, "preview_kc_humanizer.html"), "w", encoding="utf-8").write(page_preview("kc ai-humanizer preview", hum_code))
    sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]
    return {"det": len(det_code), "det_sha": sha(det_code), "hum": len(hum_code), "hum_sha": sha(hum_code), "js_ver": ver, "textin_ver": tver, "hum_q": n_q}


# ── 2026.11.29 사이트 전체 바닥 칸 코드 위젯(w202611287b0c001873df0, 바닥 칸 s202607089e4a30d088029) ──
# 11.28 내용(mobile_fix.css)은 글자 하나 바꾸지 않고 앞에 그대로 두고, 휴대폰 빠른 메뉴 · 햄버거 메뉴 펼침(mquick.css · mquick.js)을 뒤에 덧붙임
def build_mobile():
    css = open(os.path.join(SRC, "mobile_fix.css"), encoding="utf-8").read()
    qcss = minify(importantize(open(os.path.join(SRC, "mquick.css"), encoding="utf-8").read()))
    qjs = skp_js(open(os.path.join(SRC, "mquick.js"), encoding="utf-8").read())
    code = "<style>\n%s</style>\n<style>\n%s\n</style>\n<script>\n%s\n</script>\n" % (css, qcss, qjs)
    open(os.path.join(DIST, "mobile_fix_widget.html"), "w", encoding="utf-8").write(code)
    return len(code)


if __name__ == "__main__":
    print("detector", build_detector(), "detector_more", build_detector_more(), "inquiry", build_inquiry(), "pricing", build_pricing(), "pricing_tc", build_pricing_tc(), "academic", build_academic(), "humanizer", build_humanizer())
    print("hero", build_hero())
    print("skp", build_skp())
    print("kc_demo", build_kc_demo())
    print("kc_prod", build_kc_prod())
    print("mobile", build_mobile())
