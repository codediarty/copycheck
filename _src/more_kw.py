# -*- coding: utf-8 -*-
"""카피체크 요금 쪽 · 가이드 모음 쪽에만 있는 구역. 줄표(—) 없음"""

PRICING_MORE = ('<section class="sec-s"><div class="wrap-n prose"><h2>요금제, 이렇게 고르세요</h2><ul>'
                '<li><b>자기소개서 몇 문항 · 짧은 과제</b>라면 라이트가 알맞습니다. 1,500자 한 문항 휴머나이징은 약 9토큰입니다.</li>'
                '<li><b>레포트를 여러 편</b> 다듬는다면 플러스가 알맞습니다. 5,000자 레포트 한 편은 약 30토큰입니다.</li>'
                '<li><b>학위논문 · 학술지 원고</b>라면 프로를 권합니다. 본문 8만 자를 모두 다듬어도 약 480토큰입니다.</li>'
                '<li><b>여러 번 반복해 끝까지 낮추려면</b> 맥스가 토큰당 가격이 가장 낮습니다.</li></ul>'
                '<h2>토큰을 아끼는 요령</h2><ul><li>검사는 무료이니, 걸린 문단만 골라 휴머나이징하세요.</li><li>다듬은 글을 다시 넣으면 바뀔 곳이 줄어 토큰도 덜 듭니다.</li><li>같은 이메일로 다시 결제하면 쓰던 코드에 이어서 충전됩니다.</li></ul></div></section>')

GUIDE_HUB_OLD = ('<section class="sec-s"><div class="wrap-n prose"><h2>가이드, 이 순서로 읽으세요</h2><ul>'
             '<li><b>처음이라면</b>: <a href="/ai-similarity-meaning/">AI 유사도란</a>에서 숫자의 뜻을 보고, <a href="/ai-detector-false-positive/">AI 탐지기 오탐</a>으로 이어 읽으세요.</li>'
             '<li><b>숫자를 낮춰야 한다면</b>: <a href="/chatgpt-detect-avoid/">챗GPT 티 안 나게</a>, <a href="/ai-tone-remove/">AI 말투 없애기</a>, <a href="/sentence-rewrite-natural/">문장 자연스럽게 바꾸기</a> 순서가 좋습니다.</li>'
             '<li><b>검사기 결과를 받았다면</b>: <a href="/copykiller-ai-lower/">카피킬러 AI 작성률 낮추기</a>, <a href="/gptkiller-report-read/">GPT킬러 결과 보는 법</a>, <a href="/turnitin-ai-korean/">턴잇인 AI 검사</a>를 보세요.</li>'
             '<li><b>글 종류별로</b>: <a href="/thesis-ai-check/">학위논문</a>, <a href="/report-ai-check/">레포트 · 과제</a>, <a href="/resume-ai-check/">자기소개서</a>.</li></ul></div></section>')
# 2026.12.14 대표 '메인 검색이랑 색인 겹치면 안 돼': 읽는 순서를 카피체크가 맡는 쪽(검색에 나가는 쪽)으로만, 링크 글도 메인 검색어 없이(예전 글은 GUIDE_HUB_OLD)
GUIDE_HUB = ('<section class="sec-s"><div class="wrap-n prose"><h2>가이드, 이 순서로 읽으세요</h2><ul>'
             '<li><b>처음이라면</b>: <a href="/ai-similarity-meaning/">AI 유사도란</a>에서 숫자의 뜻을 보고, <a href="/ai-reader/">AI 판별기 원리와 정확도</a>로 이어 읽으세요.</li>'
             '<li><b>카피킬러 결과를 받았다면</b>: <a href="/copykiller-ai-plagiarism-rate/">카피킬러 AI 표절률 낮추는 법</a>에서 숫자의 뜻과 고치는 순서를 보세요.</li>'   # 12.14 17:40 대표
             '<li><b>직접 썼는데 AI로 나왔다면</b>: <a href="/ai-detector-false-positive/">AI 판별 오탐</a>과 <a href="/ai-writing-check/">AI 작성 여부 확인</a>을 보세요.</li>'
             '<li><b>무료로 먼저 확인하려면</b>: <a href="/ai-check-free-guide/">무료로 판별하는 법</a>, <a href="/ai-similarity-check/">AI 유사도 확인</a>.</li>'
             '<li><b>글 종류별로</b>: <a href="/resume-ai-check/">자기소개서</a>, <a href="/report-cover/">레포트 표지</a>, <a href="/ai-use-policy-check/">생성형 AI 사용 규정</a>.</li></ul></div></section>')
