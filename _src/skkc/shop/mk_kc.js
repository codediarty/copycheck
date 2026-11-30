/* 아임웹 새 디지털 상품 등록 도우미(카피클린 AI 작성률 자동 개선, A = 1~6 단계). new AsyncFunction("A","SUBMIT", 이 글) 로 실행. 2026.11.30(mk_tc.js 를 고쳐 씀) */
const RAW = 'https://raw.githubusercontent.com/codediarty/copycheck/b0eeac96320500124c0d9634f1f16aac30294e16/_src/skkc/shop/';
const fmt = n => n.toLocaleString('ko-KR');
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
const TIERS = { 1: ['4천 자', 'A4 약 3쪽', 14900, '1~3분'], 2: ['1만 자', 'A4 약 8쪽', 19900, '1~3분'], 3: ['2.5만 자', 'A4 약 20쪽', 29900, '2~4분'], 4: ['5만 자', 'A4 약 40쪽', 49900, '3~6분'], 5: ['10만 자', 'A4 약 80쪽', 79900, '5~10분'], 6: ['20만 자', 'A4 약 160쪽', 119000, '10~20분'] };
const TR = TIERS[A]; if (!TR) return { A, err: 'tier' };
const CAP = TR[0], PG = TR[1], PRICE = TR[2], MIN = TR[3];
const NAME = '[카피클린] AI 작성률 자동 개선 · ' + CAP + '까지';
const SUM = '<p>카피클린에서 검사한 문서의 AI 작성률을 자동으로 낮춰, 올린 것과 같은 형식의 파일로 드리는 상품입니다. 문서 1건 · ' + CAP + '까지 · 한 번 더 낮추기 1회 포함.</p>';
const TD = 'width:46px;padding:14px 0;vertical-align:top;font-size:15px;font-weight:800;color:#0b7a4b;';
const row = (no, t, d, last) => '<tr><td style="' + TD + (last ? '' : 'border-bottom:1px solid #eef2f6;') + '">' + no + '</td><td style="padding:14px 0;' + (last ? '' : 'border-bottom:1px solid #eef2f6;') + '"><strong style="font-size:16px;color:#0f172a;">' + t + '</strong><br><span style="font-size:15px;color:#475569;">' + d + '</span></td></tr>';
const DETAIL = '<div style="max-width:760px;margin:0 auto;font-family:\'Pretendard Variable\',Pretendard,-apple-system,BlinkMacSystemFont,sans-serif;color:#0f172a;line-height:1.7;word-break:keep-all;">'
 + '<p style="margin:0 0 6px;font-size:13px;font-weight:800;letter-spacing:0.14em;color:#0b7a4b;">COPYCLEAN · AI 작성률 자동 개선</p>'
 + '<h2 style="margin:0;font-size:28px;font-weight:800;letter-spacing:-0.03em;color:#0f172a;">AI 작성률 자동 개선 · ' + CAP + '까지</h2>'
 + '<p style="margin:12px 0 0;font-size:16px;color:#475569;">카피클린에서 무료로 검사한 문서를 결제 즉시 자동으로 개선해, 올린 것과 같은 형식(한글 · 워드 · PDF · 텍스트)의 파일로 드려요. 결제와 영수증은 성균관컨설팅 이름으로 처리됩니다.</p>'
 + '<div style="margin:26px 0 0;padding:22px 24px;border-radius:18px;background:#f3faf6;border:1px solid #cfe6da;"><p style="margin:0 0 8px;font-size:17px;font-weight:800;color:#0f172a;">이 상품에 들어 있는 것</p><p style="margin:0;font-size:15px;color:#334155;">✓ 문서 1건 자동 개선(' + CAP + '까지, ' + PG + ' 분량)<br>✓ 같은 형식의 파일 내려받기와 메일 전달<br>✓ 개선 전후 AI 작성률 비교<br>✓ 한 번 더 낮추기 1회</p></div>'
 + '<p style="margin:30px 0 4px;font-size:17px;font-weight:800;color:#0f172a;">진행 순서</p><table style="width:100%;border-collapse:collapse;"><tbody>'
 + row('01', '무료 검사', '카피클린에서 문서를 올려 AI 작성률을 먼저 확인해요.')
 + row('02', '결제', '검사한 문서의 분량에 맞는 상품이 자동으로 골라져요.')
 + row('03', '자동 개선', '결제가 끝나면 결제한 창에서 바로 시작돼요. 이 분량은 보통 ' + MIN + ' 걸려요.')
 + row('04', '파일 받기', '같은 형식의 파일을 화면에서 내려받고, 주문서에 적은 이메일로도 받아요.', true)
 + '</tbody></table>'
 + '<div style="margin:28px 0 0;padding:18px 20px;border-radius:14px;background:#ecfdf5;border:1px solid #c8eedb;"><p style="margin:0;font-size:15px;color:#064e3b;"><strong>아직 검사 전이라면</strong> 먼저 <a href="https://skkc.co.kr/ai-detector" style="color:#0b7a4b;font-weight:700;">AI 작성률 무료 검사</a>부터 해 주세요. 검사한 문서에 맞는 상품으로 바로 이어져요.</p></div>'
 + '<p style="margin:24px 0 0;font-size:13px;color:#94a3b8;">AI 작성률은 판별 모델과 정해진 판정 기준으로 계산한 추정값이며, 검사기마다 결과가 다를 수 있습니다. 숫자 · 인용 · 고유명사는 받은 뒤 원문과 대조해 주세요. 이용 조건은 성균관컨설팅 이용약관을 따릅니다. 성균관대학교 RISE 사업단 지원 · 한국AI윤리위원회 인증</p></div>';
const SEO_T = 'AI 작성률 자동 개선 · ' + CAP + '까지 | 카피클린';
const SEO_D = '카피클린에서 검사한 문서의 AI 작성률을 자동으로 낮춰 같은 형식의 파일로 받는 상품입니다. 문서 1건, ' + CAP + '까지.';

// 1. 대표 그림 · 2. 디지털 파일
const fins = deep(sr, e => e.tagName === 'INPUT' && e.type === 'file');
log.push('img ' + await setFile(fins[0], RAW + 'kc-' + A + '.jpg', 'kc-' + A + '.jpg', 'image/jpeg'));
await sleep(1800);
log.push('file ' + await setFile(fins[1], RAW + 'kc-guide.png', '카피클린-AI작성률-자동개선-이용-안내.png', 'image/png'));
await sleep(1800);
// 3. 상품명
setVal(deep(sr, e => e.placeholder === '상품명을 입력해 주세요.')[0], NAME);
// 4. 카테고리 '컨설팅'
const cbtn = deep(sr, e => e.tagName === 'BUTTON' && (e.textContent || '').trim() === '카테고리 선택')[0];
cbtn.click(); await sleep(700);
const cs = deep(document, e => e.children.length === 0 && (e.textContent || '').trim() === '컨설팅' && vis(e))[0];
if (!cs) throw new Error('no category option');
(cs.closest('label') || cs.parentElement).click(); await sleep(500);
cbtn.click(); await sleep(400);
// 5. 요약 설명(첫 Froala)
let ins = (window.FroalaEditor && FroalaEditor.INSTANCES || []).filter(i => i.el && i.el.isConnected);
ins[0].html.set(SUM); ins[0].undo && ins[0].undo.saveStep(); ins[0].events.trigger('contentChanged');
['input', 'keyup'].forEach(t => ins[0].el.dispatchEvent(new Event(t, { bubbles: true })));
// 6. 브랜드
setVal(deep(sr, e => e.placeholder === '브랜드를 입력해 주세요.')[0], '카피클린');
// 7. 판매가
const p0 = deep(sr, e => e.tagName === 'INPUT' && e.placeholder === '0' && vis(e));
setVal(p0[0], String(PRICE));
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
det.html.set(DETAIL); det.undo && det.undo.saveStep(); det.events.trigger('contentChanged');
['input', 'keyup'].forEach(t => det.el.dispatchEvent(new Event(t, { bubbles: true })));
// 10. SEO
const seoHd = deep(sr, e => e.getAttribute && e.getAttribute('role') === 'button' && /^SEO\(검색엔진 최적화\)/.test((e.textContent || '').trim()))[0];
if (seoHd && seoHd.getAttribute('aria-expanded') !== 'true') { seoHd.click(); await sleep(800); }
const st = deep(sr, e => e.tagName === 'INPUT' && /상품명과 동일하게/.test(e.placeholder || ''))[0];
const sd = deep(sr, e => e.tagName === 'TEXTAREA' && /상품 상세에 입력한/.test(e.placeholder || ''))[0];
if (st) setVal(st, SEO_T); if (sd) setVal(sd, SEO_D);
const lab = deep(sr, e => e.tagName === 'LABEL' && /검색엔진에서 제외/.test(e.textContent))[0];
const sw = lab && lab.parentElement.querySelector('[role=switch]');
if (sw && sw.getAttribute('aria-checked') !== 'true') { sw.click(); await sleep(300); }
// 확인
const okName = deep(sr, e => e.placeholder === '상품명을 입력해 주세요.')[0].value === NAME;
const okPrice = p0[0].value.replace(/,/g, '') === String(PRICE);
const okCat = deep(sr, e => e.tagName === 'BUTTON' && (e.textContent || '').trim().startsWith('컨설팅')).length > 0;
const okDisc = ['쇼핑 등급 할인', '쿠폰 할인'].every(t => { const cb = deep(sr, e => e.tagName === 'INPUT' && e.type === 'checkbox' && e.closest('label') && e.closest('label').textContent.trim() === t)[0]; return cb && !cb.checked; });
const okFile = deep(sr, e => e.children.length === 0 && /이용-안내\.png/.test(e.textContent || '')).length + deep(sr, e => /이용-안내\.png\d/.test(e.textContent || '') && e.children.length < 3).length > 0;
const okImg = deep(sr, e => e.tagName === 'IMG' && vis(e) && /cdn/.test(e.getAttribute('src') || '')).length > 0;
const okSeo = sw && sw.getAttribute('aria-checked') === 'true' && st && st.value === SEO_T;
const okText = ins[0].html.get().length > 40 && det.html.get().length > 2000;
const ok = { okName, okPrice, okCat, okDisc, okFile, okImg, okSeo, okText };
const all = Object.values(ok).every(Boolean);
if (!SUBMIT || !all) return { A, log, ok, submitted: false };
const sub = deep(sr, e => e.tagName === 'BUTTON' && (e.textContent || '').trim() === '상품 등록 완료')[0];
sub.click();
for (let i = 0; i < 40 && !/\/admin\/shopping\/product\/?$/.test(location.pathname); i++) await sleep(500);
await sleep(1500);
let first = null;
for (let i = 0; i < 20 && !first; i++) {
  const h = document.querySelector('bo-shopping-product') || document.querySelector('bo-shopping-product-list');
  const txt = deep(document, e => e.children.length === 0 && /^\[카피클린\] AI 작성률 자동 개선/.test((e.textContent || '').trim())).map(e => e.textContent.trim());
  if (txt.length) first = txt[0];
  else await sleep(500);
}
const idxs = deep(document, e => e.children.length === 0 && /^\d{3}$/.test((e.textContent || '').trim()) && vis(e)).map(e => +e.textContent.trim());
return { A, log, ok, submitted: true, url: location.pathname, first, topIdx: idxs.length ? Math.max.apply(null, idxs) : null };
