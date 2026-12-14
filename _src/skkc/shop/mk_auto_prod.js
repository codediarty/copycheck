/* 아임웹 새 디지털 상품 등록 도우미(형제 세 곳 AI 작성률 자동 개선, 19,900원). 2026.12.01
   new AsyncFunction("A","SUBMIT", 이 글) 로 실행. A = 브랜드 하나(아래 BR 의 hm · ah · cc 중 하나의 키). mk_kc1.js 를 브랜드별로 고쳐 씀
   2026.12.07 hg 더함(대표 17:26 '한국휴머나이징 … 자동화로 전환 … 19000원에'): 값 19,000 · 정상가 39,000, 손님 글에 '자동' 없음(12.03 규칙),
   그림은 hg 의 raw(그림을 올린 커밋) 주소에서. hm · ah · cc 의 글 · 값은 그대로 */
const RAW = 'https://raw.githubusercontent.com/codediarty/copycheck/95065ffb6e96919d288387c6ab62684d581bc0f7/_src/skkc/shop/auto/';
const BR = {
  hm: { name: '[Humani] AI 작성률 자동 개선', brand: 'Humani', cat: 'Humani', disp: 'Humani', eye: 'HUMANI · AI 작성률 자동 개선', page: 'https://humanai.io.kr/',
    img: 'hm-auto-0.jpg', guide: 'hm-auto-guide.png', gname: 'Humani-AI작성률-자동개선-이용-안내.png', c: '#1F5BFF', soft: '#F2F6FF', soft2: '#CCD8F6', ink: '#1A3FD6' },
  ah: { name: '[AIHuman] AI 작성률 자동 개선', brand: 'AIHuman', cat: 'AIHuman', disp: 'AIHuman', eye: 'AIHUMAN · AI 작성률 자동 개선', page: 'https://aihuman.ai.kr/',
    img: 'ah-auto-0.jpg', guide: 'ah-auto-guide.png', gname: 'AIHuman-AI작성률-자동개선-이용-안내.png', c: '#1B5BF5', soft: '#F1F5FF', soft2: '#C9D6F5', ink: '#00113A' },
  cc: { name: '[카피체크] AI 작성률 자동 개선', brand: '카피체크', cat: '컨설팅', disp: '카피체크', eye: 'COPYCHECK · AI 작성률 자동 개선', page: 'https://copycheck.skkc.co.kr/',
    img: 'cc-auto-0.jpg', guide: 'cc-auto-guide.png', gname: '카피체크-AI작성률-자동개선-이용-안내.png', c: '#07875E', soft: '#F2FAF6', soft2: '#CBE6D8', ink: '#066B4B' },
  hg: { name: '[한국휴머나이징] AI 작성률 낮추기', brand: '한국휴머나이징', cat: '한국휴머나이징', disp: '한국휴머나이징', eye: 'KOREAN HUMANIZING · AI 작성률 낮추기', page: 'https://humanizing.ai.kr/',
    img: 'hg-auto-hd.png', imgType: 'image/png', guide: 'hg-auto-guide.png', gname: '한국휴머나이징-AI작성률-낮추기-이용-안내.png', c: '#145CE0', soft: '#F2F6FE', soft2: '#CCD7F0', ink: '#082657',
    price: 19000, was: 39000, raw: 'https://raw.githubusercontent.com/codediarty/copycheck/84637373da09eee6af9433db4f46de530b4a82e7/_src/skkc/shop/auto/', noAuto: 1 }
};
const B = BR[A];
if (!B) return { A, err: 'unknown brand' };
const PRICE = B.price || 19900;
const SRC = B.raw || RAW;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const deep = (root, pred, out = []) => { for (const e of root.querySelectorAll('*')) { if (pred(e)) out.push(e); if (e.shadowRoot) deep(e.shadowRoot, pred, out); } return out; };
const vis = e => e && e.getBoundingClientRect().width > 0;
const log = [];
let sr = null;
for (let i = 0; i < 50; i++) { const h = document.querySelector('bo-shopping-product'); sr = h && h.shadowRoot; if (sr && deep(sr, e => e.tagName === 'INPUT' && e.type === 'file').length >= 2 && document.querySelectorAll('[contenteditable=true]').length >= 1) break; await sleep(400); }
if (!sr) throw new Error('no form');
if (/idx=/.test(location.search)) return { A, err: 'not a new product page' };
function setVal(el, v) {
  const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
  el.focus();
  Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, v);
  ['input', 'change'].forEach(t => el.dispatchEvent(new Event(t, { bubbles: true, composed: true })));
  el.dispatchEvent(new FocusEvent('blur', { bubbles: true, composed: true }));
}
async function setFile(input, url, name, type) {
  const b = await fetch(url, { cache: 'no-store' }).then(r => { if (!r.ok) throw new Error('fetch ' + url + ' ' + r.status); return r.blob(); });
  const f = new File([b], name, { type });
  const dt = new DataTransfer(); dt.items.add(f);
  input.files = dt.files;
  input.dispatchEvent(new Event('change', { bubbles: true, composed: true }));
  return b.size;
}
const NAME = B.name;
const SUM = '<p>' + B.disp + '에서 무료로 검사한 문서의 AI 작성률을 결제 즉시 자동으로 낮춰, 올린 것과 같은 형식의 파일로 드리는 상품입니다. 문서 전체 개선 · 이메일 자동 발송 · 보통 5분 이내 완료.</p>';
const TD = 'width:46px;padding:14px 0;vertical-align:top;font-size:15px;font-weight:800;color:' + B.c + ';';
const row = (no, t, d, last) => '<tr><td style="' + TD + (last ? '' : 'border-bottom:1px solid #eef2f6;') + '">' + no + '</td><td style="padding:14px 0;' + (last ? '' : 'border-bottom:1px solid #eef2f6;') + '"><strong style="font-size:16px;color:#0f172a;">' + t + '</strong><br><span style="font-size:15px;color:#475569;">' + d + '</span></td></tr>';
const DETAIL = '<div style="max-width:760px;margin:0 auto;font-family:\'Pretendard Variable\',Pretendard,-apple-system,BlinkMacSystemFont,sans-serif;color:#0f172a;line-height:1.7;word-break:keep-all;">'
 + '<p style="margin:0 0 6px;font-size:13px;font-weight:800;letter-spacing:0.14em;color:' + B.c + ';">' + B.eye + '</p>'
 + '<h2 style="margin:0;font-size:28px;font-weight:800;letter-spacing:-0.03em;color:#0f172a;">결제 즉시, 문서 전체를 자동으로 개선해요</h2>'
 + '<p style="margin:12px 0 0;font-size:16px;color:#475569;">' + B.disp + '에서 무료로 검사한 문서를 결제하는 순간 자동으로 개선해, 올린 것과 같은 형식(한글 · 워드 · PDF · 텍스트)의 파일로 드려요. 결제와 영수증은 성균관컨설팅 이름으로 처리됩니다.</p>'
 + '<div style="margin:26px 0 0;padding:22px 24px;border-radius:18px;background:' + B.soft + ';border:1px solid ' + B.soft2 + ';"><p style="margin:0 0 8px;font-size:17px;font-weight:800;color:#0f172a;">이 상품에 들어 있는 것</p><p style="margin:0;font-size:15px;color:#334155;">✓ 문서 1건 전체 자동 개선(블라인드로 가려진 문장까지)<br>✓ 같은 형식의 파일 내려받기와 이메일 자동 발송<br>✓ 개선 전후 AI 작성률 비교<br>✓ AI 작성률 개선 · 원문 의미 유지</p></div>'
 + '<p style="margin:30px 0 4px;font-size:17px;font-weight:800;color:#0f172a;">진행 순서</p><table style="width:100%;border-collapse:collapse;"><tbody>'
 + row('01', '무료 검사', B.disp + '에서 문서를 올려 AI 작성률을 먼저 확인해요.')
 + row('02', '결제', '검사 결과 화면에서 바로 결제해요. 회원가입은 필요 없어요.')
 + row('03', '자동 개선', '결제가 끝나면 ' + B.disp + ' 화면으로 돌아가 바로 시작돼요. 보통 5분 이내에 끝나요.')
 + row('04', '파일 받기', '같은 형식의 파일을 화면에서 내려받고, 주문서에 적은 이메일로도 자동으로 보내 드려요.', true)
 + '</tbody></table>'
 + '<div style="margin:28px 0 0;padding:18px 20px;border-radius:14px;background:' + B.soft + ';border:1px solid ' + B.soft2 + ';"><p style="margin:0;font-size:15px;color:' + B.ink + ';"><strong>아직 검사 전이라면</strong> 먼저 <a href="' + B.page + '" style="color:' + B.c + ';font-weight:700;">' + B.disp + ' 무료 검사</a>부터 해 주세요. 검사한 문서 그대로 결제와 개선으로 이어져요.</p></div>'
 + '<p style="margin:24px 0 0;font-size:13px;color:#94a3b8;">AI 작성률은 판별 모델과 정해진 판정 기준으로 계산한 추정값이며, 검사기마다 결과가 다를 수 있습니다. 숫자 · 인용 · 고유명사는 받은 뒤 원문과 대조해 주세요. 한 번 결제로 문서 1건(20만 자, A4 약 160쪽까지)을 개선합니다. 이용 조건은 성균관컨설팅 이용약관을 따릅니다.</p></div>';
const SEO_T = 'AI 작성률 자동 개선 | ' + B.disp;
const SEO_D = B.disp + '에서 검사한 문서의 AI 작성률을 결제 즉시 자동으로 낮춰, 같은 형식의 파일과 이메일로 받는 상품입니다.';
/* 12.07 hg: 손님 글에 '자동' 없이(결과로 씀). 위 글은 hm · ah · cc 그대로 */
let SUM2 = SUM, DETAIL2 = DETAIL, SEO_T2 = SEO_T, SEO_D2 = SEO_D;
if (B.noAuto) {
  SUM2 = '<p>' + B.disp + '에서 무료로 검사한 문서의 AI 작성률을 결제 즉시 낮추고 우리말답게 윤문해, 올린 것과 같은 형식의 파일로 드리는 상품입니다. 문서 전체 개선 · 결과 파일 이메일 발송 · 보통 5분 이내 완료.</p>';
  DETAIL2 = '<div style="max-width:760px;margin:0 auto;font-family:\'Pretendard Variable\',Pretendard,-apple-system,BlinkMacSystemFont,sans-serif;color:#0f172a;line-height:1.7;word-break:keep-all;">'
   + '<p style="margin:0 0 6px;font-size:13px;font-weight:800;letter-spacing:0.14em;color:' + B.c + ';">' + B.eye + '</p>'
   + '<h2 style="margin:0;font-size:28px;font-weight:800;letter-spacing:-0.03em;color:#0f172a;">결제 즉시, 문서 전체의 AI 작성률을 낮춰 드려요</h2>'
   + '<p style="margin:12px 0 0;font-size:16px;color:#475569;">' + B.disp + '에서 무료로 검사한 문서를 결제하는 순간 바로 개선을 시작해, AI 티 나는 문장을 우리말답게 윤문하고 올린 것과 같은 형식(한글 · 워드 · PDF · 텍스트)의 파일로 드려요. 결제와 영수증은 성균관컨설팅 이름으로 처리됩니다.</p>'
   + '<div style="margin:26px 0 0;padding:22px 24px;border-radius:18px;background:' + B.soft + ';border:1px solid ' + B.soft2 + ';"><p style="margin:0 0 8px;font-size:17px;font-weight:800;color:#0f172a;">이 상품에 들어 있는 것</p><p style="margin:0;font-size:15px;color:#334155;">✓ 문서 1건 전체 개선(블라인드로 가려진 문장까지)<br>✓ 같은 형식의 파일 내려받기와 이메일 발송<br>✓ 개선 전후 AI 작성률 비교<br>✓ AI 패턴 문장 윤문 · 원문의 뜻 유지</p></div>'
   + '<p style="margin:30px 0 4px;font-size:17px;font-weight:800;color:#0f172a;">진행 순서</p><table style="width:100%;border-collapse:collapse;"><tbody>'
   + row('01', '무료 검사', B.disp + '에서 문서를 올려 AI 작성률을 먼저 확인해요.')
   + row('02', '결제', '검사 결과 화면에서 바로 결제해요. 회원가입은 필요 없어요.')
   + row('03', '문서 개선', '결제가 끝나면 ' + B.disp + ' 화면으로 돌아가 바로 시작돼요. 보통 5분 이내에 끝나요.')
   + row('04', '파일 받기', '같은 형식의 파일을 화면에서 내려받고, 주문서에 적은 이메일로도 보내 드려요.', true)
   + '</tbody></table>'
   + '<div style="margin:28px 0 0;padding:18px 20px;border-radius:14px;background:' + B.soft + ';border:1px solid ' + B.soft2 + ';"><p style="margin:0;font-size:15px;color:' + B.ink + ';"><strong>아직 검사 전이라면</strong> 먼저 <a href="' + B.page + '" style="color:' + B.c + ';font-weight:700;">' + B.disp + ' 무료 검사</a>부터 해 주세요. 검사한 문서 그대로 결제와 개선으로 이어져요.</p></div>'
   + '<p style="margin:24px 0 0;font-size:13px;color:#94a3b8;">AI 작성률은 판별 모델과 정해진 판정 기준으로 계산한 추정값이며, 검사기마다 결과가 다를 수 있습니다. 숫자 · 인용 · 고유명사는 받은 뒤 원문과 대조해 주세요. PDF는 본문 글로 새 PDF를 만들어 드려요(원래 꾸밈은 달라질 수 있어요). 한 번 결제로 문서 1건(20만 자, A4 약 160쪽까지)을 개선합니다. 이용 조건은 성균관컨설팅 이용약관을 따릅니다.</p></div>';
  SEO_T2 = 'AI 작성률 낮추기 | ' + B.disp;
  SEO_D2 = B.disp + '에서 검사한 문서의 AI 작성률을 결제 즉시 낮추고 윤문해, 같은 형식의 파일과 이메일로 받는 상품입니다.';
}

// 1. 대표 그림 · 2. 디지털 파일
const fins = deep(sr, e => e.tagName === 'INPUT' && e.type === 'file');
log.push('img ' + await setFile(fins[0], SRC + B.img, B.img, B.imgType || 'image/jpeg'));
await sleep(1800);
log.push('file ' + await setFile(fins[1], SRC + B.guide, B.gname, 'image/png'));
await sleep(1800);
// 3. 상품명
setVal(deep(sr, e => e.placeholder === '상품명을 입력해 주세요.')[0], NAME);
// 4. 카테고리(목록이 길면 그 줄까지 굴려서 누름)
/* 카피체크는 고를 수 있는 '카피체크' 분류가 목록에 없어(토큰 상품 170 의 분류는 목록에 안 보임) 성균관컨설팅 상품 분류 '컨설팅'에 둠. 분류는 필수. skkc.co.kr 에는 분류별 상품 목록 쪽이 없어 손님에게 보이지 않음 */
if (B.cat) {
  const cbtn = deep(sr, e => e.tagName === 'BUTTON' && (e.textContent || '').trim() === '카테고리 선택')[0];
  cbtn.click(); await sleep(800);
  let cs = deep(document, e => e.children.length === 0 && (e.textContent || '').trim() === B.cat)[0];
  if (!cs) throw new Error('no category option ' + B.cat);
  try { cs.scrollIntoView({ block: 'center' }); } catch (e) { /* 그대로 */ }
  await sleep(300);
  (cs.closest('label') || cs.parentElement).click(); await sleep(500);
  cbtn.click(); await sleep(400);
}
// 5. 요약 설명(첫 Froala)
let ins = (window.FroalaEditor && FroalaEditor.INSTANCES || []).filter(i => i.el && i.el.isConnected);
ins[0].html.set(SUM2); ins[0].undo && ins[0].undo.saveStep(); ins[0].events.trigger('contentChanged');
['input', 'keyup'].forEach(t => ins[0].el.dispatchEvent(new Event(t, { bubbles: true })));
// 6. 브랜드
setVal(deep(sr, e => e.placeholder === '브랜드를 입력해 주세요.')[0], B.brand);
// 7. 판매가
const p0 = deep(sr, e => e.tagName === 'INPUT' && e.placeholder === '0' && vis(e));
setVal(p0[0], String(PRICE));
if (B.was && p0[1]) setVal(p0[1], String(B.was));   /* 12.07 hg: 정상가(줄 그은 값). 두 번째 '0' 칸이 정상가 */
// 8. 할인 끔
for (const t of ['쇼핑 등급 할인', '쿠폰 할인']) {
  const cb = deep(sr, e => e.tagName === 'INPUT' && e.type === 'checkbox' && e.closest('label') && e.closest('label').textContent.trim() === t)[0];
  if (cb && cb.checked) cb.click();
}
// 9. 상세 설명(에디터로 등록)
const ed = deep(sr, e => e.tagName === 'LABEL' && (e.textContent || '').trim() === '에디터로 등록')[0];
if (ed) { ed.click(); await sleep(1200); }
ins = (window.FroalaEditor && FroalaEditor.INSTANCES || []).filter(i => i.el && i.el.isConnected);
const det = ins[ins.length - 1];
if (ins.length < 2) throw new Error('detail editor missing');
det.html.set(DETAIL2); det.undo && det.undo.saveStep(); det.events.trigger('contentChanged');
['input', 'keyup'].forEach(t => det.el.dispatchEvent(new Event(t, { bubbles: true })));
// 10. SEO(검색엔진에서 제외)
const seoHd = deep(sr, e => e.getAttribute && e.getAttribute('role') === 'button' && /^SEO\(검색엔진 최적화\)/.test((e.textContent || '').trim()))[0];
if (seoHd && seoHd.getAttribute('aria-expanded') !== 'true') { seoHd.click(); await sleep(800); }
const st = deep(sr, e => e.tagName === 'INPUT' && /상품명과 동일하게/.test(e.placeholder || ''))[0];
const sd = deep(sr, e => e.tagName === 'TEXTAREA' && /상품 상세에 입력한/.test(e.placeholder || ''))[0];
if (st) setVal(st, SEO_T2); if (sd) setVal(sd, SEO_D2);
const lab = deep(sr, e => e.tagName === 'LABEL' && /검색엔진에서 제외/.test(e.textContent))[0];
const sw = lab && lab.parentElement.querySelector('[role=switch]');
if (sw && sw.getAttribute('aria-checked') !== 'true') { sw.click(); await sleep(300); }
// 확인
const okName = deep(sr, e => e.placeholder === '상품명을 입력해 주세요.')[0].value === NAME;
const okPrice = p0[0].value.replace(/,/g, '') === String(PRICE) && (!B.was || (p0[1] && p0[1].value.replace(/,/g, '') === String(B.was)));
const okCat = !B.cat || deep(sr, e => e.tagName === 'BUTTON' && (e.textContent || '').trim().startsWith(B.cat)).length > 0;
const okDisc = ['쇼핑 등급 할인', '쿠폰 할인'].every(t => { const cb = deep(sr, e => e.tagName === 'INPUT' && e.type === 'checkbox' && e.closest('label') && e.closest('label').textContent.trim() === t)[0]; return cb && !cb.checked; });
const okFile = deep(sr, e => e.children.length === 0 && /이용-안내\.png/.test(e.textContent || '')).length + deep(sr, e => /이용-안내\.png\d/.test(e.textContent || '') && e.children.length < 3).length > 0;
const okImg = deep(sr, e => e.tagName === 'IMG' && vis(e) && /cdn/.test(e.getAttribute('src') || '')).length > 0;
const okSeo = sw && sw.getAttribute('aria-checked') === 'true' && st && st.value === SEO_T2;
const okText = ins[0].html.get().length > 40 && det.html.get().length > 2000;
const ok = { okName, okPrice, okCat, okDisc, okFile, okImg, okSeo, okText };
const all = Object.values(ok).every(Boolean);
if (!SUBMIT || !all) return { A, log, ok, submitted: false };
const sub = deep(sr, e => e.tagName === 'BUTTON' && (e.textContent || '').trim() === '상품 등록 완료')[0];
sub.click();
for (let i = 0; i < 40 && !/\/admin\/shopping\/product\/?$/.test(location.pathname); i++) await sleep(500);
await sleep(1500);
let idx = null;
for (let i = 0; i < 24 && !idx; i++) {
  const hit = deep(document, e => e.children.length === 0 && (e.textContent || '').trim() === NAME)[0];
  if (hit) {
    let box = hit;
    for (let k = 0; k < 8 && box && !idx; k++) {
      box = box.parentElement;
      if (!box) break;
      const nums = deep(box, e => e.children.length === 0 && /^\d{3}$/.test((e.textContent || '').trim())).map(e => +e.textContent.trim());
      if (nums.length === 1) idx = nums[0];
    }
  }
  if (!idx) await sleep(500);
}
return { A, log, ok, submitted: true, url: location.pathname, idx };
