/* 레포트 표지 만들기(2026.12.12). 넣은 정보는 이 화면 안에서만 쓰고 어디에도 보내거나 저장하지 않습니다. */
(function () {
  'use strict';
  var root = document.getElementById('tkCover');
  if (!root) return;
  var form = root.querySelector('[data-form]');
  var box = root.querySelector('[data-box]');
  var a4 = root.querySelector('[data-a4]');
  var msg = root.querySelector('[data-msg]');
  var W = 794;

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function v(n) { var el = form.querySelector('[name="' + n + '"]'); if (!el) return ''; if (el.type === 'radio') { var c = form.querySelector('[name="' + n + '"]:checked'); return c ? c.value : ''; } return (el.value || '').trim(); }
  function say(t) { msg.textContent = t; clearTimeout(msg._t); msg._t = setTimeout(function () { msg.textContent = ''; }, 2600); }

  function dateKo(d) {
    var m = (d || '').match(/^(\d{4})-(\d{2})-(\d{2})$/);
    return m ? m[1] + '년 ' + (+m[2]) + '월 ' + (+m[3]) + '일' : '';
  }

  function rows() {
    var r = [];
    var subj = v('course'), sec = v('section');
    if (subj || sec) r.push(['과목', esc(subj) + (sec ? ' (' + esc(sec) + ')' : '')]);
    if (v('prof')) r.push(['담당 교수', esc(v('prof'))]);
    if (v('dept')) r.push(['학과', esc(v('dept'))]);
    if (v('sid')) r.push(['학번', esc(v('sid'))]);
    if (v('name')) r.push(['이름', esc(v('name'))]);
    var team = v('team').split('\n').map(function (s) { return s.trim(); }).filter(Boolean);
    if (team.length) r.push(['조원', team.map(esc).join('<br>')]);
    if (v('date')) r.push(['제출일', dateKo(v('date'))]);
    return r;
  }

  function draw() {
    var tpl = v('tpl') || 'basic', font = v('font') || 'serif';
    a4.className = 'tk-a4 t-' + tpl + ' f-' + font;
    var title = esc(v('title')) || '과제 제목';
    var sub = esc(v('sub'));
    var sch = esc(v('school'));
    var info = rows().map(function (x) { return '<tr><th>' + x[0] + '</th><td>' + x[1] + '</td></tr>'; }).join('');
    a4.innerHTML = '<div class="c-in">' +
      (sch ? '<div class="c-sch">' + sch + '</div>' : '') +
      '<div class="c-head"><h2 class="c-t">' + title + '</h2>' + (sub ? '<p class="c-st">' + sub + '</p>' : '') + '</div>' +
      (info ? '<table class="c-info"><tbody>' + info + '</tbody></table>' : '') + '</div>';
    fit();
  }

  function fit() {
    var w = box.clientWidth || W;
    a4.style.transform = 'scale(' + (w / W) + ')';
  }

  function docHtml() {
    var title = esc(v('title')) || '과제 제목', sub = esc(v('sub')), sch = esc(v('school'));
    var ff = v('font') === 'sans' ? "'맑은 고딕','Malgun Gothic',sans-serif" : "'바탕','Batang',serif";
    var info = rows().map(function (x) { return '<tr><td style="padding:4pt 14pt 4pt 0;font-weight:bold;white-space:nowrap;vertical-align:top">' + x[0] + '</td><td style="padding:4pt 0;vertical-align:top">' + x[1] + '</td></tr>'; }).join('');
    return '<div style="font-family:' + ff + '">' +
      '<p style="text-align:center;margin:0">&nbsp;</p><p style="text-align:center;margin:0">&nbsp;</p><p style="text-align:center;margin:0">&nbsp;</p><p style="text-align:center;margin:0">&nbsp;</p>' +
      '<p style="text-align:center;font-size:26pt;font-weight:bold;margin:0">' + title + '</p>' +
      (sub ? '<p style="text-align:center;font-size:14pt;margin:8pt 0 0">' + sub + '</p>' : '') +
      '<p style="margin:0">&nbsp;</p><p style="margin:0">&nbsp;</p><p style="margin:0">&nbsp;</p><p style="margin:0">&nbsp;</p><p style="margin:0">&nbsp;</p><p style="margin:0">&nbsp;</p>' +
      (info ? '<table align="right" style="font-size:12pt;border-collapse:collapse;margin-left:auto">' + info + '</table>' : '') +
      '<p style="margin:0;clear:both">&nbsp;</p><p style="margin:0">&nbsp;</p>' +
      (sch ? '<p style="text-align:center;font-size:15pt;font-weight:bold;letter-spacing:2pt;margin:0">' + sch + '</p>' : '') + '</div>';
  }

  function docText() {
    var lines = [v('title') || '과제 제목'];
    if (v('sub')) lines.push(v('sub'));
    lines.push('');
    rows().forEach(function (x) { lines.push(x[0] + ': ' + x[1].replace(/<br>/g, ', ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'")); });
    if (v('school')) { lines.push(''); lines.push(v('school')); }
    return lines.join('\n');
  }

  form.addEventListener('input', draw);
  form.addEventListener('change', draw);
  window.addEventListener('resize', fit);

  root.querySelector('[data-print]').addEventListener('click', function () {
    var host = document.createElement('div');
    host.className = 'tk-print-host';
    var clone = a4.cloneNode(true);
    clone.removeAttribute('data-a4');
    clone.style.transform = 'none';
    host.appendChild(clone);
    document.body.appendChild(host);
    document.documentElement.classList.add('tk-printing');
    var done = false;
    var clean = function () {
      if (done) return; done = true;
      document.documentElement.classList.remove('tk-printing');
      if (host.parentNode) host.parentNode.removeChild(host);
      window.removeEventListener('afterprint', clean);
    };
    window.addEventListener('afterprint', clean);
    setTimeout(function () { window.print(); setTimeout(clean, 1500); }, 60);
  });

  root.querySelector('[data-copy]').addEventListener('click', function () {
    var html = docHtml(), text = docText();
    var ok = function () { say('복사했어요. 한글 · 워드 문서 첫 쪽에 붙여 넣으세요.'); };
    try {
      if (window.ClipboardItem && navigator.clipboard && navigator.clipboard.write) {
        navigator.clipboard.write([new ClipboardItem({ 'text/html': new Blob([html], { type: 'text/html' }), 'text/plain': new Blob([text], { type: 'text/plain' }) })]).then(ok, fb);
        return;
      }
    } catch (e) { /* 아래 방식으로 */ }
    fb();
    function fb() {
      var d = document.createElement('div');
      d.contentEditable = 'true'; d.innerHTML = html; d.style.position = 'fixed'; d.style.left = '-9999px';
      document.body.appendChild(d);
      var r = document.createRange(); r.selectNodeContents(d);
      var s = window.getSelection(); s.removeAllRanges(); s.addRange(r);
      try { document.execCommand('copy'); ok(); } catch (e) { /* 복사가 막힌 브라우저 */ }
      s.removeAllRanges(); document.body.removeChild(d);
    }
  });

  root.querySelector('[data-reset]').addEventListener('click', function () {
    if (!window.confirm('입력한 내용을 모두 지울까요?')) return;
    form.querySelectorAll('input[type=text],textarea').forEach(function (x) { x.value = ''; });
    var d = form.querySelector('[name=date]');
    if (d) d.value = today();
    draw();
  });

  function today() {
    var n = new Date(), p = function (x) { return (x < 10 ? '0' : '') + x; };
    return n.getFullYear() + '-' + p(n.getMonth() + 1) + '-' + p(n.getDate());
  }
  var dEl = form.querySelector('[name=date]');
  if (dEl && !dEl.value) dEl.value = today();
  if (window.ResizeObserver) new ResizeObserver(fit).observe(box);
  draw();
})();
