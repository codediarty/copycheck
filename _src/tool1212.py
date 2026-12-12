# -*- coding: utf-8 -*-
"""대학 과제 · 자소서 무료 도구 쪽(2026.12.12 대표 11:28 '사이트마다 거기에만 있는 기능이나 자료를 하나씩 … 형제들과 겹치지도 않게 대학과제, 자소서 쪽으로').
이 사이트만 맡는 도구: 레포트 표지 만들기(/report-cover/).
- 형제 4곳이 서로 겹치지 않게 나눔: 한국휴머나이징 자소서 글자수 세기 · AIHuman 참고문헌 만들기 · Humani 레포트 · 자소서 말투 점검 · 카피체크 레포트 표지 만들기
- 주력 4곳(카피클린 · AIMarker · 카피휴먼 · 한국휴머나이저)의 검색어(AI 작성률 검사 · 낮추기, 휴머나이저, 카피킬러, AI 활용 증빙서)는 제목 · 설명에 쓰지 않음
- 도구는 브라우저 안에서만 동작(글 · 개인 정보를 서버로 보내지 않음). 모양 assets/tools.css, 동작 assets/cover.js(원본 저장소 밖 _tools1212 와 같음)
- 손님 글에 '자동' · 긴 줄표를 쓰지 않음. 쓰는 곳: build.py __main__ 의 TK.build(globals())
"""
import json
import re

TKV = "20261212a"
K = 'cc'
PATH = 'report-cover/'

S = {
 "title": "레포트 표지 만들기 · A4 표지 바로 인쇄 · PDF 저장 | 카피체크",
 "desc": "레포트 표지 만들기: 과제 제목, 과목, 담당 교수, 학과 · 학번 · 이름, 제출일을 넣으면 A4 레포트 표지가 바로 완성돼요. 디자인 3가지, 인쇄 · PDF 저장, 한글 · 워드에 붙여 넣기까지 무료입니다.",
 "eyebrow": "무료 도구 · 가입 없이 바로",
 "h1": "레포트 표지 만들기",
 "lead": "과제 정보를 넣으면 A4 레포트 표지가 바로 만들어져요. 깔끔한 디자인 세 가지 가운데 고르고, 인쇄하거나 PDF로 저장하거나 한글 · 워드에 붙여 넣으세요.",
 "tool": "<div class=\"tk\" id=\"tkCover\"><div class=\"tk-cov\"><div class=\"tk-card\"><form data-form onsubmit=\"return false\" autocomplete=\"off\"><div class=\"tk-row\"><b>디자인</b><div class=\"tk-seg\" role=\"radiogroup\" aria-label=\"표지 디자인\"><label><input type=\"radio\" name=\"tpl\" value=\"basic\" checked><span>기본</span></label><label><input type=\"radio\" name=\"tpl\" value=\"line\"><span>선 강조</span></label><label><input type=\"radio\" name=\"tpl\" value=\"table\"><span>표 형식</span></label></div></div><div class=\"tk-row\"><b>글꼴</b><div class=\"tk-seg\" role=\"radiogroup\" aria-label=\"글꼴\"><label><input type=\"radio\" name=\"font\" value=\"serif\" checked><span>명조</span></label><label><input type=\"radio\" name=\"font\" value=\"sans\"><span>고딕</span></label></div></div><div class=\"tk-grid\"><div class=\"tk-full\"><label class=\"tk-lb\" for=\"tk_title\">과제 제목</label><input class=\"tk-in\" id=\"tk_title\" type=\"text\" name=\"title\" placeholder=\"예: 기후 위기와 도시 교통 정책\" maxlength=\"80\"></div><div class=\"tk-full\"><label class=\"tk-lb\" for=\"tk_sub\">부제 <small>(선택)</small></label><input class=\"tk-in\" id=\"tk_sub\" type=\"text\" name=\"sub\" placeholder=\"예: 서울시 사례를 중심으로\" maxlength=\"80\"></div><div><label class=\"tk-lb\" for=\"tk_course\">과목명</label><input class=\"tk-in\" id=\"tk_course\" type=\"text\" name=\"course\" placeholder=\"예: 도시와 환경\"></div><div><label class=\"tk-lb\" for=\"tk_section\">분반 <small>(선택)</small></label><input class=\"tk-in\" id=\"tk_section\" type=\"text\" name=\"section\" placeholder=\"예: 02분반\"></div><div><label class=\"tk-lb\" for=\"tk_prof\">담당 교수</label><input class=\"tk-in\" id=\"tk_prof\" type=\"text\" name=\"prof\" placeholder=\"예: 홍길동 교수님\"></div><div><label class=\"tk-lb\" for=\"tk_dept\">학과</label><input class=\"tk-in\" id=\"tk_dept\" type=\"text\" name=\"dept\" placeholder=\"예: 행정학과\"></div><div><label class=\"tk-lb\" for=\"tk_sid\">학번</label><input class=\"tk-in\" id=\"tk_sid\" type=\"text\" name=\"sid\" inputmode=\"numeric\"></div><div><label class=\"tk-lb\" for=\"tk_name\">이름</label><input class=\"tk-in\" id=\"tk_name\" type=\"text\" name=\"name\"></div><div><label class=\"tk-lb\" for=\"tk_date\">제출일</label><input class=\"tk-in\" id=\"tk_date\" type=\"date\" name=\"date\"></div><div><label class=\"tk-lb\" for=\"tk_school\">학교 이름 <small>(선택)</small></label><input class=\"tk-in\" id=\"tk_school\" type=\"text\" name=\"school\"></div><div class=\"tk-full\"><label class=\"tk-lb\" for=\"tk_team\">조원 <small>(조별 과제만, 한 줄에 한 명)</small></label><textarea class=\"tk-ta\" id=\"tk_team\" name=\"team\" rows=\"3\" style=\"min-height:90px\" placeholder=\"예: 2024123456 홍길동\"></textarea></div></div></form><div class=\"tk-acts\"><button type=\"button\" class=\"tk-btn tk-btn--p\" data-print>인쇄 · PDF 저장</button><button type=\"button\" class=\"tk-btn\" data-copy>한글 · 워드용 복사</button><button type=\"button\" class=\"tk-btn tk-btn--g\" data-reset>입력 지우기</button></div><p class=\"tk-msg\" data-msg aria-live=\"polite\"></p><p class=\"tk-note\">PDF는 인쇄 창의 대상에서 'PDF로 저장'을 고르면 됩니다. 넣은 정보는 이 화면에서만 쓰고 어디에도 보내거나 저장하지 않아요.</p></div><div class=\"tk-prev\"><p class=\"tk-lb\">미리 보기 (A4)</p><div class=\"tk-prev__box\" data-box><div class=\"tk-a4 t-basic f-serif\" data-a4 aria-label=\"레포트 표지 미리 보기\"></div></div></div></div></div>",
 "faq": [
  [
   "레포트 표지는 꼭 만들어야 하나요?",
   "과제 안내에 따라 다릅니다. 종이로 내거나 표지를 요구한 과제라면 만들고, LMS 제출처럼 표지 대신 첫 쪽에 정보를 적으라는 안내가 있다면 그 안내를 따르세요."
  ],
  [
   "한글(HWP)이나 워드 파일로 받을 수 있나요?",
   "'한글 · 워드용 복사'를 누른 뒤 문서 첫 쪽에 붙여 넣으면 표지 내용이 들어갑니다. 프로그램에 따라 줄 간격과 위치가 조금 달라질 수 있어 붙여 넣은 뒤 한 번 살펴보세요. PDF가 필요하면 '인쇄 · PDF 저장'에서 'PDF로 저장'을 고르세요."
  ],
  [
   "조별 과제 표지는 어떻게 쓰나요?",
   "조원 칸에 한 줄에 한 명씩 '학번 이름'으로 적으면 표지에 조원 목록이 들어갑니다. 조장 표시가 필요하면 이름 뒤에 '(조장)'을 붙이세요."
  ],
  [
   "입력한 이름과 학번이 저장되나요?",
   "아니요. 이 화면에서만 쓰고 서버로 보내거나 저장하지 않습니다. 창을 닫으면 사라집니다."
  ],
  [
   "인쇄할 때 주소나 날짜가 함께 찍혀요.",
   "인쇄 창의 설정에서 '머리글과 바닥글'을 끄면 표지만 깔끔하게 인쇄됩니다."
  ]
 ],
 "related": [
  [
   "ai-use-policy-check/",
   "생성형 AI 사용 규정 확인"
  ],
  [
   "ai-detector-false-positive/",
   "직접 쓴 글이 AI로 나올 때"
  ],
  [
   "guide/",
   "가이드 전체"
  ]
 ],
 "cta": [
  "표지까지 만들었다면, AI 패턴 문장도 확인해 보세요",
  "파일을 올리면 AI 작성률과 AI 패턴 문장을 무료로 보여 드려요.",
  "무료로 AI 작성률 검사"
 ],
 "js": "cover.js",
 "crumb": "레포트 표지 만들기",
 "app": "레포트 표지 만들기",
 "sections": [
  [
   "레포트 표지에 들어가는 것",
   "<ul><li><strong>과제 제목</strong>: 필요하면 부제를 함께 적습니다.</li><li><strong>과목명과 분반</strong>: 같은 과목이 여러 분반이면 분반을 꼭 적으세요.</li><li><strong>담당 교수</strong>: 성함을 정확히 적습니다.</li><li><strong>학과 · 학번 · 이름</strong>: 조별 과제라면 조원 모두의 학번과 이름을 적습니다.</li><li><strong>제출일</strong></li></ul><p>학교 이름은 넣어도 되고 빼도 됩니다. 로고는 학교마다 사용 안내가 있으니, 넣고 싶다면 학교 홈페이지가 제공하는 파일을 쓰세요.</p>"
  ],
  [
   "표지가 필요 없는 경우도 있어요",
   "<p>온라인 학습 시스템(LMS)으로 내는 과제는 표지 없이 첫 쪽 위에 과목 · 학번 · 이름만 적으라고 안내하기도 합니다. 강의계획서나 과제 공지에 표지 안내가 있다면 그 안내가 먼저예요.</p>"
  ],
  [
   "파일 이름도 함께 정리하세요",
   "<p>여러 학생의 파일을 내려받는 교수님과 조교를 생각해, 파일 이름에 누구의 어떤 과제인지 드러나게 적어 주세요. '과목명_과제명_학번_이름'처럼 쓰는 경우가 많습니다. 과제 공지에 정해진 규칙이 있다면 그대로 따르세요.</p>"
  ],
  [
   "레포트 기본 형식, 이것만 확인",
   "<ul><li><strong>용지</strong>: A4 세로가 기본입니다.</li><li><strong>글꼴 · 크기 · 줄 간격</strong>: 과제 안내를 따르고, 안내가 없다면 한글 프로그램의 기본값(함초롬바탕 10pt, 줄 간격 160%)도 무난합니다.</li><li><strong>쪽 번호</strong>: 표지 다음 쪽부터 넣습니다.</li><li><strong>출처</strong>: 인용한 자료는 본문과 참고문헌에 모두 밝힙니다.</li><li><strong>표와 그림</strong>: 번호와 제목을 붙입니다.</li></ul>"
  ],
  [
   "내기 전 마지막 점검",
   "<ol><li>표지의 교수님 성함, 과목명, 학번에 틀린 글자가 없는지</li><li>쪽 번호와 목차가 맞는지</li><li>참고문헌 형식이 과제 안내와 맞는지</li><li>생성형 AI 사용 규정이 있는 과제라면 규정에 맞게 썼는지</li></ol><p>AI 작성률이 신경 쓰인다면 카피체크에서 파일을 올려 AI 작성률과 AI 패턴 문장을 무료로 먼저 확인해 보세요.</p>"
  ]
 ]
}


def _tbl(head, rows):
    return '<table class="au-tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        "".join("<th>%s</th>" % h for h in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows))


def _strip(s):
    return re.sub(r"<[^>]+>", "", s).replace("&middot;", "·").replace("&amp;", "&")


def body(ns):
    esc, AH = ns["esc"], ns["AH"]
    crumbs = ns["crumbs_html"]([(S["crumb"], PATH)])
    head = ('<section class="au-ph"><div class="au-wrap au-wrap--n">%s<p class="au-kick tk-kick">%s</p><h1 class="au-h1 au-h1--s">%s</h1><p class="au-lead">%s</p></div></section>'
            % (crumbs, esc(S["eyebrow"]), esc(S["h1"]), S["lead"]))
    tool = '<section class="tk-sec" aria-label="%s"><div class="au-wrap">%s</div></section>' % (esc(S["h1"]), S["tool"])
    toc = "".join('<li><a href="#s%d">%s</a></li>' % (i + 1, esc(h)) for i, (h, _) in enumerate(S["sections"]))
    secs = "".join('<section id="s%d"><h2>%s</h2>%s</section>' % (i + 1, esc(h), x) for i, (h, x) in enumerate(S["sections"]))
    qa = "".join('<details class="au-qa"><summary>%s<span>%s</span><i aria-hidden="true"></i></summary><p>%s</p></details>' % (AH.ic("q"), esc(q), a) for q, a in S["faq"])
    rel = "".join('<a class="au-chip" href="/%s">%s%s</a>' % (u, esc(t), AH.ic("arrow")) for u, t in S["related"])
    cta = ('<div class="au-artcta"><b>%s</b><p>%s</p><a class="au-btn au-btn--p" href="/#tool" data-tool>%s%s</a></div>'
           % (esc(S["cta"][0]), S["cta"][1], AH.ic("scan"), esc(S["cta"][2])))
    art = ('<div class="au-wrap au-wrap--n au-art"><nav class="au-toc" aria-label="이 글의 차례"><b>이 글의 차례</b><ol>%s</ol></nav>%s'
           '<section class="au-art__faq"><h2>자주 묻는 질문</h2><div class="au-faq">%s</div></section>'
           '<section class="au-art__rel"><h2>함께 보면 좋은 글</h2><div class="au-chips">%s</div></section>%s</div>') % (toc, secs, qa, rel, cta)
    return head + tool + art


def build(ns):
    SITE, BRAND = ns["SITE"], ns["BRAND"]
    url = SITE + "/" + PATH
    app = {"@type": "WebApplication", "@id": url + "#app", "name": S["app"], "url": url, "description": S["desc"],
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web", "inLanguage": "ko-KR", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}, "publisher": {"@type": "Organization", "name": BRAND}}
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in S["faq"]]}
    ns["page"](PATH, S["title"], S["desc"], body(ns), ld=[ns["ld_crumbs"]([(S["crumb"], PATH)]), app, faq], priority="0.8", lastmod="2026-12-12",
               extra_head=ns["AH"].css_link(K) + '<link rel="stylesheet" href="/assets/tools.css?v=%s">' % TKV,
               tail='<script src="/assets/%s?v=%s" defer></script>' % (S["js"], TKV))


def llms_lines(site):
    return ["- [%s](%s/%s): %s" % (S["title"].split(" | ")[0], site, PATH, S["desc"])]
