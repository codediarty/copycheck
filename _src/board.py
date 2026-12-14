# -*- coding: utf-8 -*-
"""예전 카피체크 커뮤니티 글 8편(2026.08, /board/*.html)을 새 디자인으로 다시 냄. 주소는 그대로(검색 노출 유지).
글 내용은 예전 그대로 두고, 줄표(—)만 쉼표 · 쌍점으로 바꾸고(대표 지시), 예전 외부 의뢰 링크 대신 새 검사 도구로 연결"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "old_board")


PART = r"(?=(?:이|가|을|를|은|는|의|과|와|로|으로|에|에서)\s)"


def _dash(s, title=False):
    """줄표 바꾸기: 제목은 쌍점, 본문의 끼움 말(— … —)은 괄호, 강조 뒤는 쌍점, 나머지는 쉼표 · 문장 나누기"""
    if title:
        return re.sub(r"\s*—\s*", ": ", s)
    s = re.sub(r"\s—\s([^—<]{1,60}?)\s—\s" + PART, r"(\1)", s)
    s = re.sub(r"\s—\s([^—<]{1,60}?)\s—\s", r"(\1) ", s)
    s = re.sub(r"(</strong>|</b>)\s*—\s*", r"\1: ", s)
    s = re.sub(r"(다)\s+—\s+", r"\1. ", s)
    s = re.sub(r"(\")\s+—\s+", r"\1. ", s)
    s = re.sub(r"\s*—\s*", ", ", s)
    return s.replace(", ,", ",")


def _text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def load():
    out = []
    for fn in sorted(os.listdir(SRC)):
        if not fn.endswith(".html"):
            continue
        s = open(os.path.join(SRC, fn), encoding="utf-8").read()
        art = re.search(r"<article[\s\S]*?</article>", s).group(0)
        h1 = re.search(r"<h1[^>]*>([\s\S]*?)</h1>", art).group(1)
        lede = re.search(r'<p class="lede"[^>]*>([\s\S]*?)</p>', art)
        body = re.search(r'<div itemprop="articleBody">([\s\S]*?)</div>\s*<div class="cta-box">', art)
        date = re.search(r'datetime="(\d{4}-\d{2}-\d{2})"', art).group(1)
        cat = re.search(r'<span class="cat[^"]*">([^<]*)</span>', art)
        desc = re.search(r'<meta name="description" content="([^"]*)"', s)
        title = re.search(r"<title>([^<]*)</title>", s).group(1).split(" | ")[0]
        b = body.group(1).strip() if body else ""
        b = re.sub(r'<a [^>]*href="https?://(www\.)?skkc\.co\.kr/[^"]*"[^>]*>([\s\S]*?)</a>', r'<a href="/#tool">\2</a>', b)
        b = re.sub(r"\n\s*", "\n", b)
        out.append({"slug": fn[:-5], "path": "board/" + fn, "date": date, "cat": _text(cat.group(1)) if cat else "커뮤니티",
                    "h1": _dash(_text(h1), True), "title": _dash(_text(title), True), "desc": _dash(html.unescape(desc.group(1))) if desc else "",
                    "lede": _dash(_text(lede.group(1))) if lede else "", "body": _dash(b)})
    out.sort(key=lambda x: x["date"])
    return out


POSTS = load()
# 2026.12.14 대표 '메인(카피휴먼 · 에이아이마커 · 한국휴머나이저 · 카피클린) 검색이랑 색인 겹치면 안 돼': 옛 글 제목 · 설명에서 메인 검색어를 뺌(주소 · 본문은 그대로)
TITLE_1214 = {
    "cover-ai-screening": ("자기소개서 AI 판별에서 걸리면 무슨 일이 생길까: 채용 서류 AI 판정 사례", "자기소개서 AI 판별에 걸리면 무슨 일이 생길까",
                           "자소서 AI 판별에 걸리는 문장의 공통점과 채용 AI 스크리닝에서 벌어지는 일, 그리고 제출 전 대비 방법을 정리했습니다."),
    "report-ai-detection": ("대학 레포트 AI 적발, 0점 처리까지: 과제 AI 판별에 걸리는 전형적 패턴", None,
                            "레포트 AI 판별에서 적발되는 과제의 전형적 패턴과 0점·징계로 이어지는 절차, 제출 전 점검 방법을 정리했습니다."),
    "lower-ai-similarity": ("AI 유사도 줄이는 순서: 점수가 내려가는 문장은 따로 있다", "AI 유사도 줄이는 순서: 점수가 내려가는 문장은 따로 있다",
                            "AI 유사도가 내려가는 원리를 판별 이론으로 설명합니다. 동의어 치환이 통하지 않는 이유와 실제로 점수가 내려가는 문장 만드는 법."),
    "gptkiller-score": ("AI 판정 점수, 어떤 판별기든 통하는 방법은 하나다", "AI 판정 점수, 어떤 판별기든 통하는 방법은 하나다",
                        "특정 판별기 공략이 불가능한 이유와 모든 판별기에서 점수가 내려가는 글의 조건을 정리했습니다."),
    "ai-detection-bypass-truth": ("AI 판별 피하는 툴을 찾기 전에: 우회가 아니라 '내 문장'이 답인 이유", "AI 판별 피하는 툴을 찾기 전에: 우회가 아니라 '내 문장'이 답인 이유",
                                  "우회 툴을 찾고 있는 분들께. 트릭이 위험한 이유와 오래 가는 대안을 정리했습니다."),
    "ai-humanizing": ("AI 패턴 문장 개선이란: 의미는 그대로, 문체만 사람으로", "AI 패턴 문장 개선이란: 의미는 그대로, 문체만 사람으로",
                      "AI 패턴 문장 개선(인간화 작업)의 정의와 카피체크의 4단계 작업 방식, 견적 기준을 정리했습니다."),
}
for _p in POSTS:
    if _p["slug"] in TITLE_1214:
        _t, _h, _d = TITLE_1214[_p["slug"]]
        _p["title"], _p["desc"] = _t, _d
        if _h:
            _p["h1"] = _h
