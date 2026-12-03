# 카피클린 대표 그림(공유 · 검색 썸네일)

- 2026.12.03 대표 14:16 '우측에 있는 사진은 바꿀 수 있지? 카피클린으로 쓸만한 이미지' → 후보 3안 중 대표가 **3안(초록 바탕 + 영문 CopyClean + 카피클린)** 고름.
- 파일: copyclean-og-1200x630.png(1200×630). 14:40 대표 '밑에 마지막 줄은 지우고' → 맨 아래 'skkc.co.kr · 성균관컨설팅' 줄을 빼고 가운데 글을 조금 키움(로고 584px · 카피클린 68px · 설명 33px). 네이버는 가운데를 정사각형으로 잘라 보여 주므로 로고 · 이름은 가운데 560px 안.
- 넣은 곳: 아임웹 메뉴 설정 '메뉴 대표이미지'(쪽마다 og:image). 카피클린 쪽 4곳(/ai-detector · /ai-humanizer · /copyclean-pricing · /copyclean-inquiry). 성균관컨설팅 다른 쪽은 사이트 기본 그림(파란 바탕 로고) 그대로.
- 다시 만들기: `python3 render_og.py`(1 · 2안도 함께 나옴, Pretendard 글꼴 경로는 스크립트 안).
- **14:45 대표 '카피클린 한글 글자를 좀 더 키우고 밑에 무료~낮추기 지우고 가시성 좋게, 카피클린 글씨 폰트도 개선'** → 지금 판: 영문 CopyClean 로고(흰 Copy · 민트 Clean, 540px) 아래 한글 '카피클린'을 로고와 같은 너비(540px, 글자 크기 136px)로 키우고 '카피'는 흰색 · '클린'은 민트로 영문과 짝을 맞춤. 글꼴은 영문 로고처럼 두껍고 둥근 '여기어때 잘난체'(npm @noonnu/yg-jalnan, 상업 이용 무료 · 글꼴 파일 자체 판매만 금지). 설명 줄 뺌. 가운데 정사각형(네이버 썸네일)에 로고 · 이름이 다 들어감.
- 다시 만들기(지금 판): `python3 render_og_final.py`(글꼴 경로 /home/claude/fontwork/node_modules/@noonnu/yg-jalnan, 로고는 ../copyclean-wordmark.inline.svg). 글꼴 비교에 쓴 후보: Pretendard 900 · SUIT Heavy · 나눔스퀘어 네오 Heavy · 잘난체 · 카페24 써라운드 · 검은고딕 · ONE 모바일 타이틀 · SB 어그로 B · 테나다.
