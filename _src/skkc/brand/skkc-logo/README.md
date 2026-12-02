# 성균관컨설팅 로고(2026.12.02 새 로고)

- 20:49 대표가 보낸 새 로고 네 장(흰 바탕 가로 로고 · 투명 가로 로고 · 어두운 바탕 가로 로고 · 집 마크만)으로 만든 사이트용 파일.
- 집 마크(집만 있는 그림)는 검색(네이버 · 구글 · 빙)에 나오는 사이트 아이콘 · 조직 로고로 씀.
- 원본에서 바탕을 빼 투명으로 만든 큰 판: skkc-logo-master.png(1700x356) · skkc-logo-dark-master.png · skkc-mark-master.png(1316x739).
- 만드는 스크립트: make_assets.py(바탕 빼기 · 알파 곱해 줄이기 · ICO 만들기).

## 서빙 주소(https://copycheck.skkc.co.kr/brand/skkc/)

| 파일 | 크기 | 쓰는 곳 |
|---|---|---|
| skkc-logo.png | 716x150 투명 | 홈페이지 위 메뉴 · 휴대폰 메뉴 · 바닥글(밝은 바탕) |
| skkc-logo-200.png | 955x200 투명 | 큰 화면 · 인쇄용 |
| skkc-logo-dark.png · skkc-logo-dark-200.png | 투명, 흰 글자 | 어두운 바탕 |
| skkc-mark-512.png | 512 투명 | 집 마크 일반용 |
| skkc-mark-512-white.png | 512 흰 바탕 | 검색용 조직 로고(JSON-LD Organization.logo) |
| favicon.ico | 16 · 32 · 48 흰 둥근 타일 | 아임웹 파비콘 .ico(밝은 · 어두운 탭 모두 보이게) |
| skkc-favicon-512.png | 512 흰 바탕, 마크 폭 90% | 아임웹 파비콘 .png(휴대폰 홈 화면 · 검색 결과 아이콘 152 · 196 이 여기서 만들어짐) |
| skkc-icon-196.png · skkc-icon-180.png | 흰 바탕 | 아임웹 모바일 아이콘 · 홈 화면 |
| og-skkc.png | 1200x630 남색 | 링크 미리보기(대표 공유 그림) |

## 2026.12.02 21:3x A 안(대표 선택): 한글 글자 사이 살짝 · 영어 1.2배

- 대표 21:28 '성균관컨설팅 글자가 너무 붙어 있어 아주 살짝만 벌리고 영어도 좀 더 키워서' → 현재 · A · B 시안을 보여 드리고 **A 안** 선택.
- A 안: 한글 여섯 글자 사이를 원본 기준 8px 씩 벌림(글자 사이 약 12px → 20px, 한글 줄 폭 970 → 1010). 영어 줄은 1.2배(글자 높이 35 → 42px)로 키우고 글자 사이를 줄여 한글 줄 폭에 맞춤(왼쪽 들여쓰기 · 오른쪽 끝은 원래와 같게). 한글 글자 크기 · 마크 · 세로줄은 그대로.
- 만드는 스크립트: respace.py(`python3 respace.py 원본큰판.png 결과.png 8 1.2`). 큰 판: skkc-logo-master-a.png(1740x356) · skkc-logo-dark-master-a.png(1746x357). 예전 큰 판은 그대로 둠.
- brand/skkc 의 skkc-logo · skkc-logo-200 · skkc-logo-dark · skkc-logo-dark-200 · og-skkc 를 A 안으로 바꿈(같은 이름). 집 마크 · 파비콘 파일은 그대로.

## 2026.12.02 21:4x 2안(대표 선택): 집 마크 78% · 전체 높이 46 → 39px · 한글 살짝 크게

- 대표 21:37 '로고 사이즈가 좀 커서 줄여줘, 비율이 안 맞는다, 한글 성균관컨설팅 크기는 살짝 키우고' → 현재 · 1안(마크 85%) · 2안(마크 78%) 시안을 보여 드리고 **2안** 선택.
- A 안 큰 판에서 집 마크만 0.78 배로 줄이고(글자 · 세로줄 그대로) 세로줄 가운데에 맞춰 다시 놓음(recompose.py, `python3 recompose.py A안큰판.png 결과.png 0.78`). 큰 판 skkc-logo-master-b.png(1600x279) · skkc-logo-dark-master-b.png.
- 한글 높이 비율 0.458 → 0.584. 사이트 높이 PC 46 → 39px · 휴대폰 34 → 29px · 펼침 메뉴 32 → 27px · 바닥글 폭 198 → 195px. 한글 글자는 각각 약 8% 커짐.
- brand/skkc 의 skkc-logo · -200 · -dark · -dark-200 · og-skkc 를 2안으로 바꿈(같은 이름).
