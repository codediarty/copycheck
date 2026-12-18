/* 2026.12.18 skkc 간소화 묶음(성균관컨설팅 아임웹 Footer Code 가 부름): 회원가입 창 · 주문서 이메일 오타 알림 · 상담 폼 연락처 1칸 · 카피클린 상품 쪽 · 도입 문의 글 접기. 원본 _src/skkc/imweb/skkc_simple_1218.html */
(function(){try{if(!document.getElementById('skj-style')){var st=document.createElement('style');st.id='skj-style';st.textContent=".modal_site_join_policy .skj-row{display:none!important}\n.modal_site_join_policy.skj-open .skj-row{display:block!important;margin:6px 0 0}\n.modal_site_join_policy .skj-row>.check{display:none!important}\n.skj-t{font-size:12.5px;font-weight:600;color:#374151;margin:8px 0 4px;text-align:left}\n.modal_site_join_policy[data-skj] .all-check{border:0!important;padding:0!important;margin:0 0 2px!important}\n.modal_site_join_policy[data-skj] .all-check .check{position:relative;padding-right:44px}\n.skj-see{position:absolute;right:0;top:50%;transform:translateY(-50%);font-size:13px;font-weight:500;color:#6b7280;text-decoration:underline;text-underline-offset:3px;cursor:pointer;background:none;border:0;padding:0}\n.skj-guest{margin:-4px 0 18px;padding:11px 14px;background:#f2f6ff;border:1px solid #e1e9fd;border-radius:10px;font-size:14px;font-weight:600;line-height:1.5;letter-spacing:-.2px;color:#1f4fd1;text-align:center;word-break:keep-all}\n.skj-sub{margin:-6px 0 18px;padding:11px 14px;background:#f2f6ff;border:1px solid #e1e9fd;border-radius:10px;font-size:14px;font-weight:600;line-height:1.5;letter-spacing:-.2px;color:#1f4fd1;text-align:center;word-break:keep-all}\n.skj-note{display:flex;align-items:center;gap:12px;margin:18px 0 16px;padding:12px 14px;background:#f8fafc;border:1px solid #edf1f7;border-radius:12px;text-align:left;font-size:13px;line-height:1.45;color:#6b7280}\n.skj-ic{flex:none;width:32px;height:32px;border-radius:50%;background:#eaf1ff;display:flex;align-items:center;justify-content:center}\n.skj-ic svg{width:16px;height:16px;fill:none;stroke:#175df6;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}\n.skj-nt{display:flex;flex-direction:column;gap:1px;letter-spacing:-.2px;word-break:keep-all}\n.skj-nt b{font-weight:700;color:#1f2937}\n.skj-nt span{color:#6b7280}\n.modal_site_join_policy[data-skj] h2,.skj-form h2{letter-spacing:-.5px;color:#111827}\n.modal_site_join_policy[data-skj] h2{margin-bottom:22px!important}\n.modal_site_join_policy[data-skj] .agree_tit{font-weight:600;color:#111827;letter-spacing:-.3px}\n.modal_site_join_policy[data-skj] .agree_tit .alert{font-size:13px;font-weight:600;color:#e5484d;margin-left:4px}\n.modal_site_join_policy[data-skj] .btn-block .btn,.skj-form ._join_btn{font-size:15px!important;font-weight:600!important;letter-spacing:-.2px!important}\n.modal_site_join_policy[data-skj] .btn-block .btn-default{color:#374151!important;border-color:#d1d5db!important}\n.skj-form .fileupload_profile_img{display:none!important}\n.skj-mailfix{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:10px 0 0;padding:11px 12px 11px 14px;border-radius:12px;background:#fff7ed;border:1px solid #fed7aa;color:#9a3412;font-size:13.5px;font-weight:600;line-height:1.45;word-break:keep-all;text-align:left}\n.skj-mailfix b{font-weight:800}\n.skj-mailfix button{flex:none;border:0;border-radius:9px;background:#9a3412;color:#fff;font:inherit;font-size:12.5px;font-weight:700;padding:8px 11px;white-space:nowrap;cursor:pointer}\n.skj-tel-on>*:not(.skj-tel){display:none!important}\n.skj-tel{display:block!important;width:100%!important;height:auto;min-height:44px;border:1px solid #d9dee7;border-radius:10px;padding:10px 14px;font:inherit;font-size:16px;color:#111827;background:#fff;box-sizing:border-box}\n.skj-tel::placeholder{color:#9ca3af}\nhtml.skj-251 .buy_btns ._btn_cart,html.skj-251 .pay-box ._cart_btn_child{display:none!important}\nhtml.skj-251 .buy_btns ._btn_buy{width:100%!important;margin-left:0!important}\nhtml.skj-251 .pay-box ._btn_buy.defualt{width:100%!important;margin-left:0!important}\nhtml.skj-inq .form-group.privacy>.form-control{display:none!important}\nhtml.skj-inq .form-group.privacy.skj-open>.form-control{display:block!important}\n.skj-inqsee{margin-left:8px;font-size:13px;font-weight:500;color:#6b7280;text-decoration:underline;cursor:pointer;background:none;border:0;padding:0}";(document.head||document.documentElement).appendChild(st);}}catch(e){}})();
(function(){
  var GUEST='회원가입 없이도 이용 및 구매가 가능합니다.';
  var path=location.pathname||'/', qs=location.search||'';
  var on251=/^\/shop_view\/?$/.test(path)&&/[?&]idx=251(&|$)/.test(qs), onPay=/^\/shop_payment\/?$/.test(path), onInq=/^\/copyclean-inquiry\/?$/.test(path);
  if(on251)document.documentElement.classList.add('skj-251');
  if(onInq)document.documentElement.classList.add('skj-inq');
  function setVal(el,v){try{var d=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value');d.set.call(el,v);}catch(e){el.value=v;}['input','change','keyup','blur'].forEach(function(t){el.dispatchEvent(new Event(t,{bubbles:true}));});}

  /* 1) 회원가입 창: 동의 1개 · '보기' 펼침 · 비회원 안내 · 업로드 문서 안내 */
  function policy(pm){
    var all=pm.querySelector('.all-check'),btns=pm.querySelector('.btn-block');
    var rows=[].slice.call(pm.querySelectorAll('article > .input-block')).filter(function(b){return b.querySelector('._join_agree');});
    if(!all||!btns||rows.length!==2||!all.querySelector('._check_all'))return; /* 모양이 다르면 아무것도 바꾸지 않음 */
    pm.setAttribute('data-skj','1');
    var h2=pm.querySelector('h2');if(h2)h2.textContent='회원가입';
    var g=document.createElement('div');g.className='skj-guest';g.textContent=GUEST;all.parentNode.insertBefore(g,all);
    var t=all.querySelector('.agree_tit');if(t)t.innerHTML='이용약관 · 개인정보 수집 동의<em class="alert">(필수)</em>';
    var names=['이용약관','개인정보 수집 및 이용'];
    rows.forEach(function(b,i){
      b.classList.add('skj-row');
      var inner=b.querySelector(':scope > .input-block');
      if(inner){var tt=document.createElement('div');tt.className='skj-t';tt.textContent=names[i];b.insertBefore(tt,inner);}
    });
    var chk=all.querySelector('.check');
    if(chk){var a=document.createElement('button');a.type='button';a.className='skj-see';a.textContent='보기';
      a.onclick=function(e){e.preventDefault();e.stopPropagation();pm.classList.toggle('skj-open');a.textContent=pm.classList.contains('skj-open')?'접기':'보기';};
      chk.appendChild(a);}
    var n=document.createElement('div');n.className='skj-note';n.innerHTML='<span class="skj-ic" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span><span class="skj-nt"><b>철저한 보안 관리를 위해</b><span>업로드 문서는 별도로 보관하지 않습니다.</span></span>';btns.parentNode.insertBefore(n,btns);
    var bc=btns.querySelector('.btn-default');if(bc)bc.textContent='비회원 이용';
    var bj=btns.querySelector('._join_btn');if(bj)bj.textContent='동의 후 가입';
  }
  function joinForm(mc){
    mc.setAttribute('data-skj','1');mc.classList.add('skj-form');
    var h2=mc.querySelector('h2');if(!h2)return;
    var s=document.createElement('div');s.className='skj-sub';s.textContent=GUEST;h2.parentNode.insertBefore(s,h2.nextSibling);
  }

  /* 2) 주문서 이메일 오타 알림(흔한 메일 주소만, 손님이 단추를 눌러야 고침) */
  var DOMS=['naver.com','gmail.com','daum.net','hanmail.net','kakao.com','nate.com','hotmail.com','outlook.com','icloud.com','yahoo.com','korea.kr'];
  function dl(a,b){var m=a.length,n=b.length,d=[],i,j;for(i=0;i<=m;i++){d[i]=[i];}for(j=0;j<=n;j++){d[0][j]=j;}
    for(i=1;i<=m;i++)for(j=1;j<=n;j++){var c=a[i-1]===b[j-1]?0:1;d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+c);if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])d[i][j]=Math.min(d[i][j],d[i-2][j-2]+1);}return d[m][n];}
  function letters(s){return s.replace(/[^a-z]/g,'').split('').sort().join('');}
  function suggest(v){
    var m=/^([^@\s]+)@([^@\s]+)$/.exec(String(v||'').trim().toLowerCase());if(!m)return null;
    var dom=m[2];if(DOMS.indexOf(dom)>=0)return null;
    var best=null,bd=9;
    DOMS.forEach(function(k){var x=dl(dom,k);if(x<bd){bd=x;best=k;}});
    var lim=dom.length>=8?2:1;
    if(best&&bd<=lim)return m[1]+'@'+best;
    for(var i=0;i<DOMS.length;i++){if(letters(dom)===letters(DOMS[i]))return m[1]+'@'+DOMS[i];}
    return null;
  }
  function mailfix(){
    var e=document.querySelector('input[name=ordererEmail]');if(!e||e.getAttribute('data-skj'))return;
    e.setAttribute('data-skj','1');
    var box=null;
    function check(){
      var s=suggest(e.value);
      if(!s){if(box){box.remove();box=null;}e.style.borderColor='';return;}
      var dom=s.split('@')[1];
      if(!box){box=document.createElement('div');box.className='skj-mailfix';e.parentNode.insertBefore(box,e.nextSibling);}
      box.innerHTML='<span>혹시 <b></b> 인가요?<br>결과 파일을 받을 주소예요.</span><button type="button"></button>';
      box.querySelector('b').textContent=dom;var bt=box.querySelector('button');bt.textContent=dom+' 으로 고치기';
      bt.onclick=function(ev){ev.preventDefault();setVal(e,s);check();e.focus();};
      e.style.borderColor='#fb923c';
    }
    e.addEventListener('blur',check);e.addEventListener('change',check);
    e.addEventListener('input',function(){if(box)check();});
    if(e.value)check();
  }

  /* 3) 상담 폼(아임웹 양식) 연락처 3칸 → 1칸. 적은 번호를 원래 3칸에 나눠 넣으므로 받는 값은 그대로 */
  function telOne(){
    [].slice.call(document.querySelectorAll('.phonenumber_wrap')).forEach(function(w){
      if(w.getAttribute('data-skj'))return;
      var ins=[].slice.call(w.querySelectorAll('input')).filter(function(i){return /^phonenumber[123]_/.test(i.name||'');});
      if(ins.length!==3)return;
      w.setAttribute('data-skj','1');
      var t=document.createElement('input');t.type='tel';t.className='skj-tel';t.setAttribute('inputmode','tel');t.setAttribute('autocomplete','tel');t.placeholder='휴대전화 번호 (예: 010-1234-5678)';
      var cur=ins.map(function(i){return i.value;}).join('');if(cur)t.value=ins.map(function(i){return i.value;}).filter(Boolean).join('-');
      t.addEventListener('input',function(){
        var d=String(t.value||'').replace(/\D/g,'').slice(0,11),a,b,c;
        if(/^02/.test(d)){a=d.slice(0,2);var r=d.slice(2);b=r.length>7?r.slice(0,4):r.slice(0,3);c=r.slice(b.length);}
        else{a=d.slice(0,3);var r2=d.slice(3);b=r2.length>7?r2.slice(0,4):r2.slice(0,3);c=r2.slice(b.length);}
        setVal(ins[0],a);setVal(ins[1],b);setVal(ins[2],c);
      });
      w.appendChild(t);w.classList.add('skj-tel-on');
    });
  }

  /* 4) 카피클린 상품 쪽(251) · 주문서: 휴대폰에서 채팅 단추를 결제 줄 위로 */
  function chUp(){
    if(!(on251||onPay))return;
    var h=document.querySelector('#ch-plugin-entry > div');var sr=h&&h.shadowRoot;if(!sr||sr.getElementById('skj-ch'))return;
    var s=document.createElement('style');s.id='skj-ch';s.textContent='@media (max-width:991px){[data-ch-testid="launcher"]{bottom:'+(onPay?'112px':'88px')+'!important}}';sr.appendChild(s);
  }

  /* 5) 카피클린 도입 문의: 긴 개인정보 글은 접고 '보기'(동의 체크는 그대로) */
  function inq(){
    if(!onInq)return;
    [].slice.call(document.querySelectorAll('.form-group.privacy')).forEach(function(g){
      if(g.getAttribute('data-skj')||g.closest('.modal_site_join_policy'))return;
      var lb=g.querySelector('.control-label'),fc=g.querySelector(':scope > .form-control');if(!lb||!fc)return;
      g.setAttribute('data-skj','1');
      var a=document.createElement('button');a.type='button';a.className='skj-inqsee';a.textContent='보기';
      a.onclick=function(e){e.preventDefault();g.classList.toggle('skj-open');a.textContent=g.classList.contains('skj-open')?'접기':'보기';};
      lb.appendChild(a);
    });
  }

  function scan(){
    try{var pm=document.querySelector('.modal_site_join_policy:not([data-skj])');if(pm)policy(pm);}catch(e){}
    try{var pc=document.querySelector('input[name=passwd_confirm]');if(pc){var mc=pc.closest('.modal-content');if(mc&&!mc.getAttribute('data-skj'))joinForm(mc);}}catch(e){}
    try{if(onPay)mailfix();}catch(e){}
    try{telOne();}catch(e){}
    try{chUp();}catch(e){}
    try{inq();}catch(e){}
  }
  var q=false;
  function later(){if(q)return;q=true;setTimeout(function(){q=false;scan();},40);}
  if(window.MutationObserver){new MutationObserver(later).observe(document.documentElement,{childList:true,subtree:true});}
  scan();
})();
