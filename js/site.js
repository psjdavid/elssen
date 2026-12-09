{
  const menu = document.getElementById('menu');
  const mnav = document.getElementById('mnav');
  const close = document.getElementById('mclose');
  if (menu && mnav) {
    const set = open => {
      mnav.classList.toggle('open', open);
      menu.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    };
    menu.addEventListener('click', () => set(true));
    close.addEventListener('click', () => set(false));
    document.addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
  }

  const f = document.getElementById('qf');
  if (f) {
    const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    const v = id => document.getElementById(id).value.trim();
    const done = document.getElementById('done');
    const err = document.getElementById('err');
    f.addEventListener('submit', e => {
      e.preventDefault();
      err.textContent = '';
      if (!v('qName') || !v('qTel') || !v('qBody')) { err.textContent = '이름, 연락처, 문의 내용을 입력해 주세요.'; return; }
      if (!document.getElementById('qOk').checked) { err.textContent = '개인정보 수집에 동의해 주세요.'; return; }
      const txt = `[${v('qType')}]\n회사·기관: ${v('qOrg') || '-'}\n이름: ${v('qName')}\n연락처: ${v('qTel')}\n이메일: ${v('qMail') || '-'}\n\n${v('qBody')}`;
      const href = 'mailto:smart@elssen.kr?subject=' + encodeURIComponent('[홈페이지 문의] ' + v('qType')) + '&body=' + encodeURIComponent(txt);
      done.innerHTML = `<b>문의 내용이 정리됐습니다.</b> 아래 버튼으로 메일을 보내거나, 내용을 복사해 smart@elssen.kr로 보내 주세요.<pre>${esc(txt)}</pre><div class="btns" style="margin-top:8px"><a class="btn o" href="${esc(href)}">메일 앱으로 보내기</a><button type="button" class="btn w" id="cp">내용 복사</button></div>`;
      done.hidden = false;
      document.getElementById('cp').addEventListener('click', async ev => {
        try { await navigator.clipboard.writeText(txt); ev.target.textContent = '복사됨'; }
        catch (_) { ev.target.textContent = '복사가 막혔어요. 직접 선택해 복사해 주세요'; }
      });
    });
  }

  new MutationObserver(() => {
    for (const c of document.querySelectorAll('.stack td:not([data-l])')) {
      let i = 0, p = c; while ((p = p.previousElementSibling)) i += p.colSpan;
      c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || '';
    }
  }).observe(document, { childList: true, subtree: true });
  for (const c of document.querySelectorAll('.stack td:not([data-l])')) {
    let i = 0, p = c; while ((p = p.previousElementSibling)) i += p.colSpan;
    c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || '';
  }
}

{
  // 카카오 지도: data-key에 JavaScript 키가 있을 때만 불러오고, 실패하면 약도를 그대로 둡니다.
  const box = document.getElementById('kmap');
  const key = box && box.dataset.key;
  if (key) {
    const s = document.createElement('script');
    s.src = 'https://dapi.kakao.com/v2/maps/sdk.js?autoload=false&appkey=' + encodeURIComponent(key);
    s.onload = () => kakao.maps.load(() => {
      const pos = new kakao.maps.LatLng(+box.dataset.lat, +box.dataset.lng);
      box.innerHTML = '';
      box.style.padding = '0';
      box.style.height = '360px';
      const map = new kakao.maps.Map(box, { center: pos, level: 3 });
      new kakao.maps.Marker({ map, position: pos });
      const label = document.createElement('div');
      label.textContent = box.dataset.name;
      label.style.cssText = 'padding:6px 10px;background:#1f6fa6;color:#fff;border-radius:8px;font-size:13px;font-weight:700;white-space:nowrap;margin-bottom:46px';
      new kakao.maps.CustomOverlay({ map, position: pos, content: label, yAnchor: 1 });
      map.addControl(new kakao.maps.ZoomControl(), kakao.maps.ControlPosition.RIGHT);
      window.addEventListener('resize', () => { map.relayout(); map.setCenter(pos); });
    });
    document.head.appendChild(s);
  }
}

{
  // 홈 슬라이드: 화살표·점·좌우 키, 7초마다 자동 넘김 (움직임 줄이기 설정 시 멈춤)
  const box = document.getElementById('slides');
  if (box) {
    const slides = [...box.children];
    const dots = document.getElementById('sDots');
    let i = 0, timer = null;
    slides.forEach((_, n) => {
      const b = document.createElement('button');
      b.setAttribute('aria-label', (n + 1) + '번 슬라이드');
      b.addEventListener('click', () => { go(n); stop(); });
      dots.appendChild(b);
    });
    const mark = () => [...dots.children].forEach((d, n) => d.setAttribute('aria-current', String(n === i)));
    const go = n => { i = (n + slides.length) % slides.length; box.scrollTo({ left: box.clientWidth * i }); mark(); };
    const stop = () => { clearInterval(timer); timer = null; };
    document.getElementById('sPrev').addEventListener('click', () => { go(i - 1); stop(); });
    document.getElementById('sNext').addEventListener('click', () => { go(i + 1); stop(); });
    box.addEventListener('scroll', () => { const n = Math.round(box.scrollLeft / box.clientWidth); if (n !== i) { i = n; mark(); } }, { passive: true });
    document.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'ArrowRight') go(i + 1); });
    mark();
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) timer = setInterval(() => go(i + 1), 7000);
    box.addEventListener('pointerdown', stop);
  }
}
