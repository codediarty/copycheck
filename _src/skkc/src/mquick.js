/* 2026.11.29 대표: '폰으로 하면 햄버거 버튼을 또 누르고 그 안에서 또 누르고 3번인가? 계속 눌러야 하는 불편함 … 편의성이 떨어지고 구매전환이 떨어져'.
   1) 휴대폰 햄버거 메뉴에서 '컨설팅 의뢰' · '카피클린' 두 묶음만 처음부터 펼쳐 둠(누르면 접히는 것은 그대로). 결제 · 상담 쪽이 두 번에 감.
      18:03 대표 '마이페이지는 뜨지 말고, 산학연 연구소 · 컨설팅 분야는 펼치지 말고(다 펼치면 너무 길어서), 컨설팅 의뢰 · 카피클린만 펼쳐줘, 카피클린은 붙이는 게 나으면 그렇게'.
      마이페이지 칸은 휴대폰 메뉴에서만 숨김(mquick.css, 지우지 않음). 머리글 · 휴대폰 메뉴의 '카피 클린' 글자는 '카피클린'으로 보이게 바꿈.
   2) 휴대폰(900px 이하) 아래 고정 빠른 메뉴 4칸: AI 무료검사 · 전문가 매칭 · 바로 결제 · 채팅 상담. 한 번에 감.
      바로 결제는 카피클린 쪽에서는 /copyclean-pricing 결제 칸, 그 밖에서는 /pricing 결제 칸(크레딧 고르는 곳)으로 바로 내려감.
      채팅 상담은 쪽 안 채널톡 창을 엶. 휴대폰에서만 채널톡 동그란 단추를 숨김(같은 상담을 아래 칸에서 열기 때문, PC 는 그대로).
   3) 결제 칸 주소(#spcPay · #ccpPay)로 들어오거나 같은 쪽에서 그 링크를 누르면 고정 머리글에 가리지 않게 자리를 맞춤(PC 도).
   상품 · 주문서 · 장바구니 · 결제 완료 · 로그인 쪽에는 빠른 메뉴를 띄우지 않음(아임웹 구매 단추, 형제 사이트 손님 결제 화면과 겹치지 않게).
   원래 머리글 · 메뉴 코드는 하나도 바꾸지 않음. 이 부분을 빼면 예전 그대로. */
(function () {
  if (window.__SKQ__) return;
  window.__SKQ__ = 1;
  var W = window, D = document, path = location.pathname || '/';
  var MQ = W.matchMedia ? W.matchMedia('(max-width: 900px)') : null;
  function isMobile() { return MQ ? MQ.matches : W.innerWidth <= 900; }

  function fixNames() {
    var roots = [D.getElementById('sgkHeader'), D.getElementById('sgkMobileMenu')];
    for (var r = 0; r < roots.length; r++) {
      if (!roots[r] || !D.createTreeWalker) continue;
      var tw = D.createTreeWalker(roots[r], 4, null, false), n;
      while ((n = tw.nextNode())) {
        if (/카피 클린/.test(n.nodeValue || '')) n.nodeValue = n.nodeValue.replace(/카피 클린/g, '카피클린');
      }
    }
  }
  function openGroups() {
    var m = D.getElementById('sgkMobileMenu');
    if (!m) return false;
    if (m.getAttribute('data-skq')) return true;
    m.setAttribute('data-skq', '1');
    var lis = m.querySelectorAll('.sgk-hd__mobile-menu > li');
    for (var i = 0; i < lis.length; i++) {
      var tg = lis[i].querySelector('.sgk-hd__m-toggle');
      if (tg && /컨설팅\s*의뢰|카피\s*클린/.test(tg.textContent || '')) lis[i].classList.add('is-open');
    }
    fixNames();
    return true;
  }
  if (!openGroups()) {
    var tries = 0, tm = setInterval(function () { if (openGroups() || ++tries > 20) clearInterval(tm); }, 250);
  }

  function headH() {
    var h = D.getElementById('sgkHeader');
    return h ? h.getBoundingClientRect().height : 0;
  }
  function goTo(id, smooth) {
    var el = D.getElementById(id);
    if (!el) return false;
    var y = el.getBoundingClientRect().top + (W.pageYOffset || D.documentElement.scrollTop) - headH() - 12;
    try { W.scrollTo({ top: Math.max(0, y), behavior: smooth ? 'smooth' : 'auto' }); } catch (e) { W.scrollTo(0, Math.max(0, y)); }
    return true;
  }
  var PAYS = { spcPay: 1, ccpPay: 1 };
  var h0 = (location.hash || '').slice(1);
  if (PAYS[h0]) {
    setTimeout(function () { goTo(h0); }, 400);
    setTimeout(function () { goTo(h0); }, 1400);
  }

  /* 같은 쪽의 결제 칸 링크(#spcPay · #ccpPay, 첫 화면 단추 · 아래 빠른 메뉴)는 아임웹 # 처리보다 먼저 받아 머리글 아래에 맞춰 내려감 */
  D.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var m = (a.getAttribute('href') || '').match(/^(\/[^#]*)?#(spcPay|ccpPay)$/);
    if (!m || (m[1] && m[1] !== path) || !D.getElementById(m[2])) return;
    e.preventDefault();
    e.stopPropagation();
    goTo(m[2], true);
  }, true);

  if (/^\/(shop_|login|site_join|backpg|827489292|admin)/.test(path)) return;

  var CC = /^\/(ai-detector|ai-humanizer|copyclean-pricing|copyclean-inquiry|ai-similarity)(\/|$)/.test(path);
  var CHAT = 'https:\/\/skcdesk.channel.io\/home';
  var IC = {
    check: '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="m9 14 2 2 4-4"/>',
    match: '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0"/><path d="m16 11 2 2 4-4"/>',
    pay: '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/><path d="M6 15h4"/>',
    chat: '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8"/><path d="M8 13h5"/>'
  };
  var items = [
    ['check', 'AI 무료검사', '/ai-detector', /^\/ai-detector(\/|$)/],
    ['match', '전문가 매칭', '/expert-matching', /^\/expert-matching(\/|$)/],
    ['pay', '바로 결제', CC ? '/copyclean-pricing#ccpPay' : '/pricing#spcPay', /^\/(pricing|copyclean-pricing)(\/|$)/],
    ['chat', '채팅 상담', CHAT, null]
  ];
  var nav = D.createElement('nav');
  nav.className = 'skq' + (CC ? ' skq--cc' : '');
  nav.setAttribute('aria-label', '빠른 메뉴');
  var html = '';
  for (var i = 0; i < items.length; i++) {
    var it = items[i], cur = it[3] && it[3].test(path);
    html += '<a href="' + it[2] + '" class="skq-' + it[0] + '"' + (cur ? ' aria-current="page"' : '') +
      (it[0] === 'chat' ? ' target="_blank" rel="noopener"' : '') +
      '><svg viewBox="0 0 24 24" aria-hidden="true">' + IC[it[0]] + '</svg><span>' + it[1] + '</span></a>';
  }
  nav.innerHTML = html;
  D.body.appendChild(nav);
  D.documentElement.classList.add('skq-on');

  function chReady() { return typeof W.ChannelIO === 'function' && !!D.getElementById('ch-plugin'); }
  nav.querySelector('.skq-chat').addEventListener('click', function (e) {
    if (!chReady()) return;
    e.preventDefault();
    try { W.ChannelIO('showMessenger'); } catch (x) { W.open(CHAT, '_blank'); }
  });

  function chHide() { if (isMobile() && chReady()) { try { W.ChannelIO('hideChannelButton'); } catch (x) { } } }
  function chShow() { if (chReady()) { try { W.ChannelIO('showChannelButton'); } catch (x) { } } }
  var waits = [300, 1200, 2500, 5000, 9000, 15000];
  for (var k = 0; k < waits.length; k++) setTimeout(chHide, waits[k]);
  if (typeof W.ChannelIO === 'function') {
    try {
      W.ChannelIO('onShowMessenger', function () { nav.classList.add('is-hide'); });
      W.ChannelIO('onHideMessenger', function () { nav.classList.remove('is-hide'); chHide(); });
    } catch (x) { }
  }
  if (MQ) {
    var onMQ = function () { if (isMobile()) chHide(); else chShow(); };
    if (MQ.addEventListener) MQ.addEventListener('change', onMQ); else if (MQ.addListener) MQ.addListener(onMQ);
  }

  var typing = /^(INPUT|TEXTAREA|SELECT)$/;
  D.addEventListener('focusin', function (e) {
    var t = e.target;
    if (t && (typing.test(t.tagName) || t.isContentEditable) && !(t.type === 'checkbox' || t.type === 'radio' || t.type === 'button' || t.type === 'submit')) nav.classList.add('is-typing');
  });
  D.addEventListener('focusout', function () {
    setTimeout(function () {
      var a = D.activeElement;
      if (!a || !(typing.test(a.tagName) || a.isContentEditable)) nav.classList.remove('is-typing');
    }, 60);
  });
})();
