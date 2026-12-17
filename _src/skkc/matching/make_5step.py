# 전문가 매칭 위젯(w20260708f58b25d346e94) 단계 줄이기 + '접수 완료' 문구 판을 만든다.
# 입력: widget_before.html (지금 라이브, SHA-256 앞 16자 d01e988bd710ee8b)
# 출력: widget_after.html
# 바꾸는 곳마다 '정확히 한 번' 나오는지 확인하고 바꾼다.
import hashlib, sys

src = open('../backup/expert-matching_w20260708f58b25d346e94_before_20261217.html', encoding='utf-8').read()
assert hashlib.sha256(src.encode()).hexdigest()[:16] == 'd01e988bd710ee8b', 'before 코드가 라이브 판과 다름'
s = src


def one(old, new, where=None):
    global s
    hay = s if where is None else where
    n = hay.count(old)
    if n != 1:
        sys.exit('찾는 글이 %d번 나옴: %r' % (n, old[:80]))
    if where is None:
        s = s.replace(old, new)
    return hay.replace(old, new)


def cut(a, b):
    i = s.index(a)
    j = s.index(b, i)
    return i, j


# ---------- 1. 화면 묶기 (STEP 2 = 작업 유형 + 진행 단계, STEP 3 = 전공 + 일정) ----------
M2 = '    <!-- STEP 2: 작업 유형 선택 -->'
M3 = '    <!-- STEP 3: 전공 분야 선택 -->'
M4 = '    <!-- STEP 4: 현재 진행 상황 -->'
M5 = '    <!-- STEP 5: 일정 선택 -->'
M6 = '    <!-- STEP 6: AI 요약 -->'
for m in (M2, M3, M4, M5, M6):
    assert s.count(m) == 1, m
i2, i3 = s.index(M2), s.index(M3)
i4, i5, i6 = s.index(M4), s.index(M5), s.index(M6)
b3, b4, b5 = s[i3:i4], s[i4:i5], s[i5:i6]
NAV = '      <div class="skku-nav-buttons">'


def grid(block, gid):
    a = block.index('      <div class="skku-options-grid" id="%s">' % gid)
    return block[a:block.index(NAV, a)]


g3 = grid(b3, 'step3Options').replace(
    '<div class="skku-options-grid" id="step3Options">',
    '<div class="skku-options-grid skku-grid-2" id="step3Options">', 1)
g4 = grid(b4, 'step4Options')
g5 = grid(b5, 'step5Options')

new2 = '''    <!-- STEP 2: 작업 유형 + 현재 진행 단계 (2026.12.17 두 화면을 한 화면으로) -->
    <div class="skku-step" id="step2">
      <div class="skku-step-header">
        <span class="skku-step-label">STEP 2 / 5</span>
        <h2 class="skku-step-title">작업 유형과 <br class="show-mobile">현재 진행 단계를 골라 주세요</h2>
        <p class="skku-step-desc" id="step2Desc">두 가지를 고르시면 <br class="show-mobile">바로 다음 단계로 넘어갑니다.</p>
      </div>
      <div class="skku-sub-q" id="step2QA"><span class="skku-sub-q-num">1</span>도움이 필요한 작업 유형</div>
      <div class="skku-options-grid skku-grid-2" id="step2Options"></div>
      <div class="skku-sub-q skku-sub-q-next" id="step2QB"><span class="skku-sub-q-num">2</span>현재 진행 단계</div>
''' + g4 + NAV + '''
        <button class="skku-btn skku-btn-back" onclick="goToStep(1)">이전</button>
      </div>
    </div>

'''
new3 = '''    <!-- STEP 3: 전공 분야 + 희망 일정 (2026.12.17 두 화면을 한 화면으로) -->
    <div class="skku-step" id="step3">
      <div class="skku-step-header">
        <span class="skku-step-label">STEP 3 / 5</span>
        <h2 class="skku-step-title">전공 분야와 <br class="show-mobile">희망 일정을 골라 주세요</h2>
        <p class="skku-step-desc">의뢰 주제에 맞는 전공 전문가가 <br class="show-mobile">일정에 맞춰 배정됩니다.</p>
      </div>
      <div class="skku-sub-q" id="step3QA"><span class="skku-sub-q-num">1</span>전공 및 연구 분야</div>
''' + g3 + '''      <div class="skku-sub-q skku-sub-q-next" id="step3QB"><span class="skku-sub-q-num">2</span>언제까지 결과가 필요하신가요?</div>
''' + g5 + NAV + '''
        <button class="skku-btn skku-btn-back" onclick="goToStep(2)">이전</button>
      </div>
    </div>

'''
s = s[:i2] + new2 + new3 + s[i6:]

# ---------- 2. 단계 표시 ----------
one('        <span class="skku-step-label">1단계</span>', '        <span class="skku-step-label">STEP 1 / 5</span>')

# ---------- 3. STEP 4 / 5 요청 내용(예전 6단계) ----------
one('''        <div class="skku-ai-badge">
          <svg width="18" height="18" viewBox="0 0 24 24"><path d="M12 2L14.5 9H22L16 14L18.5 21L12 17L5.5 21L8 14L2 9H9.5L12 2Z"/></svg>
          <span>AI가 1차 분석을 완료했어요</span>
        </div>
        <h2 class="skku-step-title-ai">요청 내용을 바탕으로 <br class="show-mobile">의뢰 제안서를 정리했습니다</h2>
        <p class="skku-step-desc-ai">하단의 세부 요청 사항을 작성해주시면, <br class="show-mobile">최종 AI 분석을 거쳐 가장 적합한 전문가로 정밀 매칭해드립니다.</p>''',
    '''        <span class="skku-step-label">STEP 4 / 5</span>
        <h2 class="skku-step-title-ai">고르신 내용을 <br class="show-mobile">이렇게 정리했어요</h2>
        <p class="skku-step-desc-ai">자세한 요청을 적어 주시면 <br class="show-mobile">담당 전문가가 더 정확하게 준비합니다.</p>''')
one('''          <span class="skku-request-required">필수</span>
          <span class="skku-request-title">세부 요청 사항을 <br class="show-mobile">자유롭게 작성해 주세요.</span>''',
    '''          <span class="skku-request-required skku-request-optional">선택</span>
          <span class="skku-request-title">세부 요청 사항을 <br class="show-mobile">자유롭게 적어 주세요.</span>''')
one('''        <textarea class="skku-textarea skku-request-textarea" id="step6RequestInput" placeholder="의뢰 내용을 입력해주시면 AI가 자동으로 정리·분석하여 구조화합니다." required></textarea>''',
    '''        <div class="skku-chip-row" id="step6Chips"></div>
        <textarea class="skku-textarea skku-request-textarea" id="step6RequestInput" placeholder="예) 석사 논문 3장, 심사 의견 반영이 필요해요. 12월 말 제출이에요."></textarea>''')
one('<span class="skku-btn-matching-text">전문가 매칭 요청하기</span>', '<span class="skku-btn-matching-text">다음</span>')
one('''        <button class="skku-btn skku-btn-back" onclick="goToStep(5)">이전</button>''',
    '''        <button class="skku-btn skku-btn-back" onclick="goToStep(3)">이전</button>''')

# ---------- 4. 10초 '전문가 탐색' 화면 · '매칭 완료' 화면 빼기 ----------
a, b = cut('    <!-- STEP 7: 매칭 중 -->', '    <!-- STEP 8: 연락처 확인 -->')
s = s[:a] + s[b:]

# ---------- 5. STEP 5 / 5 연락처(예전 8단계) ----------
one('        <span class="skku-step-label">STEP 8</span>', '        <span class="skku-step-label">STEP 5 / 5</span>')
one('<p class="skku-step-desc">전문가 매칭 결과 안내를 위해<br>휴대전화 번호를 남겨 주세요.</p>',
    '<p class="skku-step-desc">담당 전문가가 <strong>12시간 안에</strong> 연락드릴<br>휴대전화 번호를 남겨 주세요.</p>')
one('<div class="skku-checkbox-desc">매칭 결과를 전화 또는 문자로 빠르게 안내해 드립니다.</div>',
    '<div class="skku-checkbox-desc">담당 전문가가 전화 또는 문자로 연락드립니다.</div>')
one('''<button class="skku-btn skku-btn-back" onclick="goToStep('7_1')">이전</button>''',
    '''<button class="skku-btn skku-btn-back" onclick="goBackFromContact()">이전</button>''')

# ---------- 6. 완료 화면 ----------
one('<h2 class="skku-complete-title">전문가 배정이 <strong>완료</strong>되었습니다.</h2>',
    '<h2 class="skku-complete-title">접수가 <strong>완료</strong>되었습니다.</h2>')
one('<p class="skku-complete-desc">매칭된 전문가가 검토 후<br>최대한 빠르게 연락드릴 예정입니다.</p>',
    '<p class="skku-complete-desc">담당 전문가가 요청 내용을 확인한 뒤<br><strong>12시간 안에</strong> 연락드립니다.</p>')

# ---------- 7. 모양(덧붙임) ----------
CSS = '''
/* ========================================
  2026.12.17 단계 줄이기: 한 화면에 두 질문 · 요청 예시 칩
  ======================================== */
.skku-sub-q { display: flex !important; align-items: center !important; gap: 10px !important; font-size: 18px !important; font-weight: 700 !important; color: #111827 !important; margin: 0 0 16px !important; scroll-margin-top: 160px !important; }
.skku-sub-q-next { margin-top: 44px !important; }
.skku-sub-q-num { display: inline-flex !important; align-items: center !important; justify-content: center !important; flex: none !important; width: 26px !important; height: 26px !important; border-radius: 50% !important; background: var(--skku-indigo-light) !important; color: var(--skku-indigo) !important; font-size: 14px !important; font-weight: 800 !important; }
.skku-sub-q.done .skku-sub-q-num { background: var(--skku-indigo) !important; color: #ffffff !important; font-size: 0 !important; }
.skku-sub-q.done .skku-sub-q-num::after { content: '\\2713'; font-size: 14px; }
.skku-sub-q.need { animation: skkuNeed 0.9s ease 2; }
@keyframes skkuNeed { 0%, 100% { color: #111827; } 50% { color: var(--skku-indigo); } }
.skku-options-grid.skku-grid-2 { display: grid !important; grid-template-columns: 1fr 1fr !important; gap: 12px !important; }
.skku-grid-2 .skku-option-card { padding: 20px 22px !important; display: flex !important; flex-direction: column !important; justify-content: center !important; }
.skku-grid-2 .skku-option-title { margin-bottom: 0 !important; }
.skku-grid-2 .skku-option-card:has(.skku-option-desc), .skku-grid-2 .skku-option-card:has(.skku-option-input) { grid-column: 1 / -1 !important; }
.skku-grid-2 .skku-option-card:has(.skku-option-desc) .skku-option-title { margin-bottom: 6px !important; }
.skku-request-required.skku-request-optional { background: var(--skku-indigo-light) !important; color: var(--skku-indigo) !important; }
.skku-chip-row { display: flex !important; flex-wrap: wrap !important; gap: 8px !important; margin: 0 0 12px !important; }
.skku-chip-row:empty { display: none !important; }
.skku-chip { border: 1px solid #d6e2fd !important; background: #ffffff !important; color: var(--skku-indigo) !important; font-size: 14px !important; font-weight: 600 !important; padding: 8px 13px !important; border-radius: 999px !important; cursor: pointer !important; line-height: 1.2 !important; font-family: inherit !important; }
.skku-chip.on { background: var(--skku-indigo) !important; border-color: var(--skku-indigo) !important; color: #ffffff !important; }
@media screen and (max-width: 640px) {
  .skku-sub-q { font-size: 16px !important; }
  .skku-sub-q-next { margin-top: 36px !important; }
  .skku-options-grid.skku-grid-2 { gap: 10px !important; }
  .skku-grid-2 .skku-option-card { padding: 16px 14px !important; }
}
'''
k = s.index('</style>')
s = s[:k] + CSS + s[k:]

# ---------- 8. 움직임 ----------
# 8-1. 분야를 바꾸면 작업 유형을 다시 고르게
one('''  function generateStep2Options() {
    var container = document.getElementById('step2Options');''',
    '''  function generateStep2Options() {
    var container = document.getElementById('step2Options');
    formData.step2 = ''; formData.step2Other = '';   // 2026.12.17 분야를 바꾸면 작업 유형을 다시 고름(한 화면 두 질문)
    skkuMark('step2QA', false); skkuMark('step2QB', formData.step4);''')
# 8-2. 작업 유형을 고르면: 진행 단계까지 골랐으면 STEP 3, 아니면 진행 단계로 내려감
one('''          setTimeout(function() {
            goToStep(3);
          }, 300);''',
    '''          setTimeout(function() {
            skkuStep2Check();
          }, 300);''')
one('''    if (otherInput) formData.step2Other = otherInput.value;
    goToStep(3);''',
    '''    if (otherInput) formData.step2Other = otherInput.value;
    skkuStep2Check();''')
one('''    setupOptionCardsAutoNext('step4Options', 'step4', function() {
      goToStep(5);
    });''',
    '''    setupOptionCardsAutoNext('step4Options', 'step4', function() {
      skkuStep2Check();
    });''')
# 8-3. 전공 · 일정
one('''        formData.step3Other = document.getElementById('step3OtherInput')?.value || '';
      }
      goToStep(4);''',
    '''        formData.step3Other = document.getElementById('step3OtherInput')?.value || '';
      }
      skkuStep3Check();''')
one('''    formData.step3Other = document.getElementById('step3OtherInput')?.value || '';
    goToStep(4);''',
    '''    formData.step3Other = document.getElementById('step3OtherInput')?.value || '';
    skkuStep3Check();''')
one('''        formData.step5Date = document.getElementById('step5DateInput')?.value || '';
      }
      updateSummary();
      goToStep(6);''',
    '''        formData.step5Date = document.getElementById('step5DateInput')?.value || '';
      }
      skkuStep3Check();''')
one('''    formData.step5Date = document.getElementById('step5DateInput')?.value || '';
    updateSummary();
    goToStep(6);''',
    '''    formData.step5Date = document.getElementById('step5DateInput')?.value || '';
    skkuStep3Check();''')
# 8-4. 요청 내용은 선택, 다음은 바로 연락처
one('''      // 필수 입력 검증
      if (!requestValue) {
        requestError.style.display = 'block';
        requestInput.focus();
        requestInput.style.borderColor = '#ff4757';
        return;
      }
''',
    '''      // 2026.12.17 세부 요청은 선택(비워도 넘어감)
''')
one('''      setTimeout(function() {
        btn.classList.remove('loading');
        goToStep(7);
        console.log('STEP 6 클릭 - runMatchingAnimation 호출 시도');
        if (typeof window.runMatchingAnimation === 'function') {
          window.runMatchingAnimation();
        } else {
          console.error('runMatchingAnimation 함수를 찾을 수 없음');
        }
      }, 500);''',
    '''      setTimeout(function() {
        btn.classList.remove('loading');
        goToStep(8);   // 2026.12.17 10초 '전문가 탐색' 화면 · '매칭 완료' 화면 없이 바로 연락처로
      }, 300);''')
# 8-5. 도움 함수(한 화면 두 질문, 예시 칩, 연락처에서 이전)
HELP = '''
  // ===== 2026.12.17 단계 줄이기: 한 화면에 두 질문 =====
  function skkuMark(id, on) {
    var el = document.getElementById(id);
    if (el) el.classList.toggle('done', !!on);
  }
  function skkuScrollTo(id) {
    var el = document.getElementById(id);
    if (!el) return;
    var y = el.getBoundingClientRect().top + window.pageYOffset - 140;
    window.scrollTo({ top: y < 0 ? 0 : y, behavior: 'smooth' });
    el.classList.remove('need'); void el.offsetWidth; el.classList.add('need');
  }
  // STEP 2: 작업 유형 + 진행 단계를 다 고르면 STEP 3 으로
  function skkuStep2Check() {
    skkuMark('step2QA', formData.step2);
    skkuMark('step2QB', formData.step4);
    if (formData.step2 && formData.step4) { goToStep(3); return; }
    skkuScrollTo(formData.step2 ? 'step2QB' : 'step2QA');
  }
  // STEP 3: 전공 + 일정을 다 고르면 STEP 4(요청 내용) 로
  function skkuStep3Check() {
    skkuMark('step3QA', formData.step3);
    skkuMark('step3QB', formData.step5);
    if (formData.step3 && formData.step5) { updateSummary(); skkuChips(); goToStep(6); return; }
    skkuScrollTo(formData.step3 ? 'step3QB' : 'step3QA');
  }
  // STEP 4: 요청 예시 칩(누르면 글 칸에 더해지고, 다시 누르면 빠짐)
  var skkuChipData = {
    '논문 컨설팅': ['심사 의견 반영', '목차 · 구성 점검', '통계 분석 · 결과 해석', '제출 전 최종 점검'],
    '대학·대학원 과제': ['주제 잡기', '분량 · 형식 맞추기', '참고문헌 정리', '제출 전 최종 점검'],
    'AI 작성률 검사·개선': ['AI 작성률 낮추기', '카피킬러 결과 확인', '문장 다듬기', '마감이 급해요'],
    '문서 교정·교열': ['문장 다듬기', '오탈자 · 띄어쓰기', '형식 · 분량 맞추기', '번역 · 요약'],
    '데이터·통계분석': ['분석 방법 상담', 'SPSS · R 분석', '결과 표 정리', '결과 해석'],
    '설문조사·데이터 수집': ['설문 문항 만들기', '응답 모으기', '자료 정리 · 코딩', '분석까지 함께']
  };
  var skkuChipDefault = ['제출 전 최종 점검', '마감이 급해요', '자료를 먼저 보내고 싶어요'];
  function skkuChips() {
    var row = document.getElementById('step6Chips');
    var ta = document.getElementById('step6RequestInput');
    if (!row || !ta) return;
    var list = skkuChipData[formData.step1] || skkuChipDefault;
    row.innerHTML = '';
    list.forEach(function(t) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'skku-chip';
      b.textContent = '+ ' + t;
      b.addEventListener('click', function() {
        var parts = ta.value.split(/\\s*,\\s*/).filter(function(x) { return x.trim() !== ''; });
        var at = parts.indexOf(t);
        if (at >= 0) { parts.splice(at, 1); b.classList.remove('on'); b.textContent = '+ ' + t; }
        else { parts.push(t); b.classList.add('on'); b.textContent = t; }
        ta.value = parts.join(', ');
      });
      row.appendChild(b);
    });
  }
  // STEP 5(연락처)에서 이전: 기타는 1단계로, 나머지는 요청 내용으로
  window.goBackFromContact = function() {
    goToStep(formData.step1 === '기타' ? 1 : 6);
  };
'''
one('''  // 전문가 정보 업데이트 (고정 텍스트 유지 - 더 이상 동적 변경 안 함)''',
    HELP + '''
  // 전문가 정보 업데이트 (고정 텍스트 유지 - 더 이상 동적 변경 안 함)''')

# 8-6. 예전 분야 이름(카드에는 없음)으로 들어오면 일정이 있는 STEP 3 으로
one('''      if (formData.step1 === '카피킬러·GPT킬러 유사도 개선') {
        goToStep(5);''',
    '''      if (formData.step1 === '카피킬러·GPT킬러 유사도 개선') {
        goToStep(3);''')

# ---------- 확인 ----------
# runMatchingAnimation 함수(10초 화면용)는 이제 부르지 않지만 코드에는 그대로 둠
for gone in ['goToStep(4)', 'goToStep(5)', 'goToStep(7)', '전문가 배정이', '전문가 매칭이 완료되었습니다',
             '매칭된 전문가 정보', 'AI가 1차 분석', '최종 AI 분석', 'AI가 자동으로', 'id="step4"', 'id="step5"', 'id="step7"', 'id="step7_1"']:
    assert gone not in s, '남아 있음: ' + gone
for need in ['id="step4Options"', 'id="step5Options"', 'id="step3Options"', 'id="step2Options"', 'id="skkuCalendar"', 'id="step6RequestInput"',
             'id="step8Next"', 'GOOGLE_SHEET_URL', '접수가 <strong>완료</strong>', '12시간 안에']:
    assert s.count(need) >= 1, '없음: ' + need
import difflib
added = [l for l in difflib.unified_diff(src.splitlines(), s.splitlines(), lineterm='', n=0) if l.startswith('+') and not l.startswith('+++')]
assert not any('\u2014' in l for l in added), '긴 줄표가 들어감'
for w in ['자동', '충분', '수강', '자격증', '선착순', '민간', '수료']:
    assert not any(w in l for l in added), '쓰지 않는 말: ' + w
open('expert-matching_5step_20261217.html', 'w', encoding='utf-8').write(s)
print('before', len(src), 'after', len(s), hashlib.sha256(s.encode()).hexdigest()[:16])
