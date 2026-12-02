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

## 2026.12.02 21:5x 글씨 색 1안(대표 선택): 한글 #143171 · 영어 #64748B · 세로줄 #CBD5E1

- 대표 21:41 '글씨색이 좀 따로 놀지 않아? 우리 사이트 메인 배경이랑' → 현재 · 1안(사이트 파랑 계열 남색) · 2안(마크 지붕 남색) · 3안(메뉴 글자색)을 휴대폰 첫 화면에 실제로 놓고 보여 드리고 **1안** 선택.
- 한글 #01162B(거의 검정) → #143171(사이트 파랑 #175DF6 와 같은 색상의 깊은 남색, 첫 화면 버튼 글자 #0C42BE 와 같은 계열). 영어 #505152(무채색) → #64748B(사이트 회색). 세로줄 #1E2226 → #CBD5E1. 집 마크 색은 그대로.
- 만드는 스크립트 recolor.py(`python3 recolor.py 큰판.png 결과.png '#143171' '#64748b' '#cbd5e1'`), 큰 판 skkc-logo-master-c.png(1600x279). 어두운 바탕 판(흰 글자) · 링크 미리보기는 그대로.

## 2026.12.02 21:5x 한글 간격 2안(대표 선택) + 글씨 색 1안 = 지금 쓰는 판(D)

- 대표 21:49 '지금도 한글이 너무 붙어 있는 느낌' → 글자 사이(글자 높이 대비) 지금 13% · 1안 17% · 2안 21% · 3안 25% 시안 → **2안** 선택.
- 만드는 순서: `respace.py 원본큰판 r.png 22 1.2` → `recompose.py r.png m.png 0.78` → `recolor.py m.png 결과.png '#143171' '#64748b' '#cbd5e1'`(어두운 바탕 판은 글씨 흰색 그대로라 recolor 안 함).
- 큰 판 skkc-logo-master-d.png(1670x279) · skkc-logo-dark-master-d.png(1675x280). brand/skkc 의 로고 다섯 파일 · og-skkc 를 이 판으로 바꿈.
- 사이트 높이는 그대로(PC 39 · 휴대폰 29 · 펼침 메뉴 27), 폭만 조금 넓어짐(PC 약 233px). 바닥글 폭 204px.

## 2026.12.02 22:17 대표가 보낸 새 로고 묶음(벡터) = v2(22:55 v3 전까지 쓰던 판)

- 대표가 skkc-logo_1.svg 와 skkc-logo-files_1.zip 을 보내며 '이걸로 잘 반영해봐'. 묶음 그대로 docs/brand/skkc/v2/ 에 둠(https://copycheck.skkc.co.kr/brand/skkc/v2/).
  - 가로 로고: skkc-logo.svg(912.74x157.49) · skkc-logo.png(3490x600) · skkc-logo-header.png(908x156)
  - 어두운 바탕용 흰 로고: skkc-logo-white.svg · .png · -header.png / 한 색: skkc-logo-mono.svg · .png
  - 집 마크: skkc-symbol.svg · .png / 앱 아이콘(파랑 둥근 타일 + 흰 집): skkc-app-icon.svg · -512.png · -180.png · favicon-32.png
- 색: 한글 #173273 · 영어 #4B5563 · 세로줄 #D1D5DB · 지붕 #0B1F4D→#173B8F · 기둥 아래 #175DF6 · 땅 곡선 #10A366→#0A794A→#132E6E. 앱 아이콘 바탕 #173273→#0C42BE.
- 여기서 더 만든 것(같은 폴더): favicon.ico(앱 아이콘 16 · 32 · 48) · skkc-app-icon-square.svg / -512-square.png / -180-square.png(모서리 둥글림 없앤 판, 휴대폰 홈 화면은 기기가 알아서 둥글게 자르기 때문) · skkc-symbol-512-white.png(흰 바탕 512, 검색용 조직 로고) · og-skkc.png(1200x630, 앱 아이콘과 같은 파랑 바탕에 흰 로고 폭 600).
- 한글 높이 비율 0.585(이전 판과 같음) → 사이트 높이 PC 39 · 휴대폰 29 · 펼침 메뉴 27 그대로, 바닥글 폭 197px.

## 2026.12.02 22:55 대표가 보낸 새 로고 묶음 2(벡터) = v3(23:04 v4 전까지 잠깐 쓴 판)

- 대표가 skkc-logo_2.svg 와 skkc-logo-files_2.zip 을 보내며 '이걸로 해줘'. 묶음 그대로 docs/brand/skkc/v3/ 에 둠(https://copycheck.skkc.co.kr/brand/skkc/v3/).
- v2 와 다른 점: 가로 로고 세 가지(skkc-logo · skkc-logo-white · skkc-logo-mono)의 한글 글자 사이가 넓어짐(높이 200px 기준 약 21px → 28~33px), 전체 폭 912.74 → 950.41, 세로줄 x 312 → 316. 한글 높이 비율 0.585 → 0.575. 색은 같음.
- 집 마크(skkc-symbol) · 앱 아이콘(skkc-app-icon)은 그림이 v2 와 똑같음(파일 안 서명 정보만 다름). 그래서 파비콘 · 휴대폰 홈 화면 아이콘 · 검색용 조직 로고는 v2 파일을 그대로 씀.
- 여기서 더 만든 것(같은 폴더): skkc-logo-200.png(1207x200, 사이트 위 메뉴 · 바닥글 로고, svg 의 width · height 를 viewBox 값으로 맞춘 뒤 rsvg-convert -h 200) · og-skkc.png(1200x630, v2 와 같은 바탕(대각선 #173273 → #0C42BE + 가운데 은은한 빛)에 새 흰 로고 폭 600).
- 사이트 높이 PC 39 · 휴대폰 29 · 펼침 메뉴 27 그대로(한글 높이 차이 0.4px 정도), 폭만 넓어짐(PC 약 235px). 바닥글 폭 205px.

## 2026.12.02 23:04 대표가 보낸 새 로고 묶음 3(벡터) = 지금 쓰는 판(v4)

- 대표가 skkc-logo_3.svg 와 skkc-logo-files_3.zip 을 보내며 '이걸로 잘 반영해봐'. 묶음 그대로 docs/brand/skkc/v4/ 에 둠(https://copycheck.skkc.co.kr/brand/skkc/v4/).
- v3 와 다른 점: 가로 로고 세 가지(skkc-logo · skkc-logo-white · skkc-logo-mono)에서 집 마크를 72% 로 줄이고(translate(0 22.049) scale(0.72)) 글자 쪽으로 당김. 세로줄 x 316 → 233.04, 전체 폭 950.41 → 867.45. 한글 · 영어 글자 크기와 글자 사이는 v3 그대로(한글 높이 비율 0.575).
- 집 마크 · 앱 아이콘 · favicon-32 는 v3 와 같은 파일(바이트까지 같음). 파비콘 · 휴대폰 홈 화면 아이콘 · 검색용 조직 로고는 v2 파일 그대로.
- 여기서 더 만든 것: skkc-logo-200.png(1102x200, 사이트 로고) · og-skkc.png(1200x630, 같은 바탕에 새 흰 로고 폭 600, 보이는 부분이 세로 가운데).
- 사이트 높이 PC 39 · 휴대폰 29 · 펼침 메뉴 27 그대로(한글 크기 v3 와 같음), 폭은 줄어듦(PC 약 215px). 바닥글 폭 187px. 구매 완료 페이지 배지 높이 26px(폭 143px).
