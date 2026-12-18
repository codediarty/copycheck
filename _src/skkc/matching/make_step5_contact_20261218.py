# 매칭 위젯 STEP 5(연락처) 손질: 동의 칸 대신 안내 한 줄 · 이메일 칸 바로 · 칸 간격 줄임 (2026.12.18, 대표 승인 11:12)
# 지금 판(03dac109f491f1b4)에서 바꿀 곳마다 '정확히 한 번' 확인하고 바꾼다.
import hashlib, sys
src = open('expert-matching_5step_20261217.html', encoding='utf-8').read()
assert hashlib.sha256(src.encode()).hexdigest()[:16] == '03dac109f491f1b4', 'before SHA mismatch'
s = src

def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)

# 1) 위 안내 문장 숨김(아래 안내 한 줄이 대신함)
rep('''      <p style="font-size: 14px; color: var(--skku-text-secondary); margin-bottom: 20px; line-height: 1.6;">
        입력하신 정보는<br>상담 안내 목적 외에는 사용되지 않습니다.
      </p>''',
'''      <p class="skku-contact-old" style="display: none; font-size: 14px; color: var(--skku-text-secondary); margin-bottom: 20px; line-height: 1.6;">
        입력하신 정보는<br>상담 안내 목적 외에는 사용되지 않습니다.
      </p>''')

# 2) 이메일 칸 늘 열림(선택 그대로)
rep('<div class="skku-checkbox-item" data-type="email">',
    '<div class="skku-checkbox-item checked" data-type="email" data-open="1">')

# 3) 개인정보 동의 칸 숨김 + 안내 한 줄
rep('''      <!-- 개인정보 동의 -->
      <div class="skku-privacy-agree" style="margin-top: 24px;''',
'''      <!-- 개인정보 동의: 2026.12.18 체크 칸 대신 아래 안내 한 줄(대표 승인). 되돌리려면 display:none 을 빼고 updateStep8Button 의 isValid 를 원래대로 -->
      <div class="skku-privacy-agree" style="display: none; margin-top: 24px;''')
rep('''      <div class="skku-nav-buttons">
        <button class="skku-btn skku-btn-back" onclick="goBackFromContact()">이전</button>''',
'''      <div class="skku-contact-note">
        <span class="skku-contact-note-ic" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span>
        <span class="skku-contact-note-tx"><b>입력하신 연락처는 상담 안내에만 사용합니다.</b><button type="button" onclick="openPrivacyModal()">개인정보처리방침 보기</button></span>
      </div>

      <div class="skku-nav-buttons">
        <button class="skku-btn skku-btn-back" onclick="goBackFromContact()">이전</button>''')

# 4) CSS 더하기
rep('/* 매칭 기준 카드 */',
'''/* 2026.12.18 STEP 5 연락처: 동의 칸 대신 안내 한 줄, 두 칸 늘 열림, 간격 줄임 */
#step8 .skku-checkbox-group { margin-top: 16px !important; gap: 12px !important; }
#step8 .skku-checkbox-item { padding: 18px !important; cursor: default !important; }
#step8 .skku-checkbox-item.checked { background: #ffffff !important; border: 1px solid #e5e7eb !important; }
#step8 .skku-checkbox-item:focus-within { border-color: var(--skku-indigo) !important; box-shadow: 0 0 0 3px rgba(23, 93, 246, 0.08) !important; }
#step8 .skku-checkbox-box { display: none !important; }
#step8 .skku-checkbox-input { margin-top: 12px !important; }
.skku-contact-note { display: flex !important; align-items: center !important; gap: 12px !important; margin: 16px 0 4px !important; padding: 12px 14px !important; background: #f8fafc !important; border: 1px solid #edf1f7 !important; border-radius: 12px !important; text-align: left !important; }
.skku-contact-note-ic { flex: none !important; width: 32px !important; height: 32px !important; border-radius: 50% !important; background: #eaf1ff !important; display: flex !important; align-items: center !important; justify-content: center !important; }
.skku-contact-note-ic svg { width: 16px !important; height: 16px !important; fill: none !important; stroke: #175df6 !important; stroke-width: 2 !important; stroke-linecap: round !important; stroke-linejoin: round !important; }
.skku-contact-note-tx { display: flex !important; flex-direction: column !important; align-items: flex-start !important; gap: 2px !important; font-size: 13px !important; line-height: 1.45 !important; letter-spacing: -0.2px !important; color: #6b7280 !important; word-break: keep-all !important; }
.skku-contact-note-tx b { font-weight: 600 !important; color: #1f2937 !important; }
.skku-contact-note-tx button { background: none !important; border: 0 !important; padding: 0 !important; margin: 0 !important; font-size: 13px !important; font-weight: 400 !important; color: #6b7280 !important; text-decoration: underline !important; text-underline-offset: 3px !important; cursor: pointer !important; }

/* 매칭 기준 카드 */''')

# 5) 이메일 칸을 눌러도 닫히지 않게
rep("if (this.getAttribute('data-required') === '1') {",
    "if (this.getAttribute('data-required') === '1' || this.getAttribute('data-open') === '1') {")

# 6) 접수 단추 조건에서 동의 칸 뺌
rep('const isValid = contactValid && privacyChecked;',
    'const isValid = contactValid;   // 2026.12.18 개인정보 동의 칸 대신 안내 한 줄(대표 승인)')

open('expert-matching_5step_20261218.html', 'w', encoding='utf-8').write(s)
print(len(src), len(s), hashlib.sha256(s.encode()).hexdigest()[:16])
