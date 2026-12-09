/* Scroll system shared by the home and profession pages. Everything is complete at rest; scroll only adds motion. */
(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var narrow = window.matchMedia('(max-width: 980px)');
  var root = document.documentElement, top = document.getElementById('top');
  var lead = document.querySelector('[data-lead]');            /* the dark opening block the header sits over */
  var track = document.getElementById('track'), hero = document.getElementById('hero'), c1 = document.getElementById('c1');
  var clamp = function(x){ return x < 0 ? 0 : x > 1 ? 1 : x; };
  var ss = function(a, b, x){ x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
  var $ = function(id){ return document.getElementById(id); };

  /* statements whose words light up in order */
  var says = [].map.call(document.querySelectorAll('[data-words]'), function(p){
    var parts = p.textContent.trim().split(/\s+/), words = []; p.textContent = '';
    parts.forEach(function(t, i){
      var s = document.createElement('span'); s.className = 'wd'; s.textContent = t;
      p.appendChild(s); if (i < parts.length - 1) p.appendChild(document.createTextNode(' ')); words.push(s);
    });
    return {el:p, words:words};
  });
  var progEls = [].slice.call(document.querySelectorAll('[data-prog]'));

  /* the year: a cursor that moves one month at a time */
  var yr = $('yr'), yrTrack = $('yrTrack'), yrPanel = $('yrPanel'), yrGrid = $('yrGrid'), month = -1;
  var caps = yr ? [].slice.call(yr.querySelectorAll('.yr-caps li')) : [];
  var heads = yr ? [].slice.call(yr.querySelectorAll('.yr-row.mo b')) : [];
  var rows = yr ? [].map.call(yr.querySelectorAll('.yr-row:not(.mo)'), function(r){ return r.querySelectorAll('i'); }) : [];
  function setMonth(m){
    if (m === month) return; month = m;
    yrGrid.style.setProperty('--m', m);
    caps.forEach(function(c, i){ c.classList.toggle('cur', i === m); });
    heads.forEach(function(h, i){ h.classList.toggle('cur', i === m); });
    rows.forEach(function(cells){ for (var i = 0; i < cells.length; i++) cells[i].classList.toggle('past', i < m); });
  }

  var cur = 0, target = 0, raf = 0;
  function measure(){
    var vh = window.innerHeight, y = window.scrollY || 0;
    if (lead) top.classList.toggle('solid', y > lead.offsetHeight - 80);
    root.style.setProperty('--page', (y / Math.max(1, root.scrollHeight - vh)).toFixed(4));
    if (reduce) return;
    if (track) { var span = track.offsetHeight - hero.offsetHeight; target = span > 0 ? clamp(y / span) : 0; }

    if (yr) {
      var host = narrow.matches ? yrTrack : yr, r0 = host.getBoundingClientRect();
      var pinH = narrow.matches ? yrPanel.offsetHeight : vh, off = narrow.matches ? 64 : 0;
      setMonth(Math.min(11, Math.floor(clamp((off - r0.top) / Math.max(1, r0.height - pinH)) * 12.6)));
    }

    says.forEach(function(s){
      var mr = s.el.getBoundingClientRect();
      var n = Math.round(clamp((vh * .84 - mr.top) / (mr.height + vh * .16)) * s.words.length);
      for (var i = 0; i < s.words.length; i++) s.words[i].classList.toggle('lit', i < n);
    });

    progEls.forEach(function(el){
      var r = el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      var v = el.getAttribute('data-prog') === 'draw'
        ? clamp((vh * .84 - r.top) / (r.height + vh * .12))
        : clamp((vh - r.top) / (vh + r.height));
      el.style.setProperty('--v', v.toFixed(4));
      var sel = el.getAttribute('data-steps');
      if (sel) { var kids = el.querySelectorAll(sel); for (var k = 0; k < kids.length; k++) kids[k].classList.toggle('on', v > (k + .12) / kids.length); }
    });
  }
  function paint(){
    raf = 0;
    cur += (target - cur) * .11;                       /* eased, so the planes glide instead of stepping */
    if (Math.abs(target - cur) < .0004) cur = target; else raf = requestAnimationFrame(paint);
    var s = hero.style, a = ss(.04, .4, cur);
    s.setProperty('--p', cur.toFixed(4));
    s.setProperty('--sun', ss(.14, .66, cur).toFixed(4));
    s.setProperty('--c1', a.toFixed(4));
    s.setProperty('--c2', ss(.48, .78, cur).toFixed(4));
    s.setProperty('--end', ss(.9, 1, cur).toFixed(4));
    c1.style.pointerEvents = a > .6 ? 'none' : '';
  }
  function onScroll(){ measure(); if (hero && !reduce && !raf) raf = requestAnimationFrame(paint); }
  window.addEventListener('scroll', onScroll, {passive:true});
  window.addEventListener('resize', onScroll);
  if (yr) setMonth(0);
  onScroll();

  /* figures count up once, the first time they are seen */
  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){
        if (!e.isIntersecting) return; io.unobserve(e.target);
        var el = e.target, end = +el.getAttribute('data-count'), pre = el.getAttribute('data-pre') || '', suf = el.getAttribute('data-suf') || '', t0 = performance.now();
        (function tick(t){
          var k = clamp((t - t0) / 1200), v = end * (1 - Math.pow(1 - k, 3));
          el.textContent = pre + Math.round(v).toLocaleString('en-US') + suf;
          if (k < 1) requestAnimationFrame(tick);
        })(t0);
      });
    }, {threshold:.6});
    [].forEach.call(document.querySelectorAll('[data-count]'), function(el){ io.observe(el); });
  }

  /* engineers: lump sum against the same monthly amount, at an assumed return */
  var model = $('model');
  if (model) {
    var L = $('mL'), M = $('mM'), R = $('mR'), A0 = 62, A1 = 100, N = (A1 - A0) * 12;
    var X0 = 44, X1 = 548, Y0 = 16, Y1 = 196;
    var usd = function(n){ return '$' + Math.round(n).toLocaleString('en-US'); };
    var bal = function(l, m, r, k){ var i = Math.pow(1 + r, 1 / 12) - 1; if (Math.abs(i) < 1e-9) return l - m * k; var g = Math.pow(1 + i, k); return l * g - m * (g - 1) / i; };
    function calc(){
      var l = +L.value, m = +M.value, r = +R.value / 100, pts = [], end = N, top = l;
      for (var k = 0; k <= N; k += 3) { var b = bal(l, m, r, k); if (b <= 0) { end = k - 3 + 3 * bal(l, m, r, k - 3) / (bal(l, m, r, k - 3) - b); pts.push([end, 0]); break; } pts.push([k, b]); if (b > top) top = b; }
      var x = function(k){ return X0 + (X1 - X0) * k / N; }, yv = function(b){ return Y1 - (Y1 - Y0) * b / top; };
      var d = pts.map(function(p, i){ return (i ? 'L' : 'M') + x(p[0]).toFixed(1) + ' ' + yv(p[1]).toFixed(1); }).join('');
      $('mLine').setAttribute('d', d);
      $('mArea').setAttribute('d', d + 'L' + x(pts[pts.length - 1][0]).toFixed(1) + ' ' + Y1 + 'L' + X0 + ' ' + Y1 + 'Z');
      var lasts = end < N, age = A0 + end / 12;
      $('mDot').setAttribute('cx', x(end).toFixed(1)); $('mDot').setAttribute('cy', lasts ? Y1 : yv(pts[pts.length - 1][1]).toFixed(1));
      $('mTop').textContent = usd(top);
      $('mAge').textContent = lasts ? 'Age ' + Math.floor(age) : 'Past 100';
      var lo = -.05, hi = .4, need;                    /* return at which the lump sum reaches exactly zero at 95 */
      if (bal(l, m, hi, 396) < 0) need = null; else { for (var j = 0; j < 50; j++) { var mid = (lo + hi) / 2; if (bal(l, m, mid, 396) > 0) hi = mid; else lo = mid; } need = hi; }
      $('mNeed').textContent = need === null ? 'Above 40%' : (need * 100).toFixed(1) + '% a year';
      $('mLOut').textContent = usd(l); $('mMOut').textContent = usd(m); $('mROut').textContent = (+R.value).toFixed(2).replace(/0$/, '') + '%';
      [L, M, R].forEach(function(el){ el.style.setProperty('--f', ((el.value - el.min) / (el.max - el.min) * 100) + '%'); });
    }
    model.addEventListener('input', calc); model.addEventListener('submit', function(e){ e.preventDefault(); }); calc();
  }
})();

/* advisor pages: two equity illustrations */
(function(){
  var $ = function(id){ return document.getElementById(id); };
  var usd = function(n){ return '$' + Math.round(n).toLocaleString('en-US'); };
  function fill(r){ r.style.setProperty('--f', ((r.value - r.min) / (r.max - r.min) * 100) + '%'); }
  var rsu = $('rsuCalc'), iso = $('isoCalc');
  if (rsu) {
    var vest = $('vest');
    var calcRsu = function(){
      var v = +vest.value, br = +rsu.querySelector('input[name=br]:checked').value / 100;
      var held = .22 * Math.min(v, 1e6) + .37 * Math.max(v - 1e6, 0), owed = v * br, gap = owed - held, base = Math.max(owed, held);
      $('vestOut').textContent = usd(v); $('oHeld').textContent = usd(held); $('oGap').textContent = usd(Math.abs(gap));
      $('gapLabel').textContent = gap >= 0 ? 'Still due at filing' : 'Withheld above your bracket';
      $('barHeld').style.width = (Math.min(held, owed) / base * 100) + '%';
      $('barShort').style.width = (Math.abs(gap) / base * 100) + '%';
      $('barShort').style.opacity = gap >= 0 ? 1 : .35;
      fill(vest);
    };
    rsu.addEventListener('input', calcRsu); rsu.addEventListener('submit', function(e){ e.preventDefault(); }); calcRsu();
  }
  if (iso) {
    var isoN = $('isoN'), isoK = $('isoK'), isoV = $('isoV');
    var calcIso = function(){
      var n = +isoN.value, k = +isoK.value, v = +isoV.value, cost = n * k, spread = n * Math.max(v - k, 0), tot = Math.max(cost + spread, 1);
      $('isoNOut').textContent = n.toLocaleString('en-US'); $('isoKOut').textContent = '$' + k.toFixed(2); $('isoVOut').textContent = '$' + v;
      $('isoCost').textContent = usd(cost); $('isoSpread').textContent = usd(spread);
      $('isoBarA').style.width = (cost / tot * 100) + '%'; $('isoBarB').style.width = (spread / tot * 100) + '%';
      [isoN, isoK, isoV].forEach(fill);
    };
    iso.addEventListener('input', calcIso); iso.addEventListener('submit', function(e){ e.preventDefault(); }); calcIso();
  }
})();

/* home option B: the statement that comes apart */
(function(){
  var track = document.getElementById('decon'); if (!track) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var stage = track.querySelector('.dc'), cur = 0, target = 0, raf = 0, step = -1;
  var clamp = function(x){ return x < 0 ? 0 : x > 1 ? 1 : x; };
  var ease = function(a, b, x){ x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
  function paint(){
    raf = 0; cur += (target - cur) * .14; if (Math.abs(target - cur) < .0005) cur = target;
    var close = ease(.86, .97, cur);
    stage.style.setProperty('--tilt', (ease(.04, .17, cur) * (1 - close * .45)).toFixed(4));
    stage.style.setProperty('--open', (ease(.1, .24, cur) * (1 - close)).toFixed(4));
    var s = cur < .13 ? 0 : cur < .32 ? 1 : cur < .5 ? 2 : cur < .68 ? 3 : cur < .85 ? 4 : 5;
    if (s !== step) { step = s; stage.setAttribute('data-s', s); }
    if (cur !== target) raf = requestAnimationFrame(paint);
  }
  function measure(){
    var span = track.offsetHeight - window.innerHeight;
    target = clamp(-track.getBoundingClientRect().top / Math.max(1, span));
    if (!raf) raf = requestAnimationFrame(paint);
  }
  window.addEventListener('scroll', measure, {passive:true}); window.addEventListener('resize', measure); measure();
})();

/* home option C: a frame sequence played by the scrollbar */
(function(){
  var track = document.getElementById('film'); if (!track) return;
  var stage = track.querySelector('.fm'), cv = stage.querySelector('canvas'), ctx = cv.getContext('2d');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var N = +track.getAttribute('data-frames'), small = window.matchMedia('(max-width: 980px)').matches;
  var set = small ? 'm' : 'd', frames = new Array(N), cur = 0, target = 0, raf = 0, step = -1, shown = -1;
  var url = function(i){ return 'film/' + set + '/f' + ('00' + (i + 1)).slice(-3) + '.webp'; };
  if (reduce) { stage.querySelector('.fm-poster').src = url(N - 1); return; }
  if (small) { cv.width = 592; cv.height = 576; stage.querySelector('.fm-poster').src = url(0); }
  var clamp = function(x){ return x < 0 ? 0 : x > 1 ? 1 : x; };
  var ramp = function(a, b, x){ return clamp((x - a) / (b - a)); };
  var ease = function(x){ return x * x * (3 - 2 * x); };

  /* load coarse to fine, six at a time, so a fast scroller always has a near frame */
  var order = [0], seen = {0:1};
  for (var gap = 32; gap >= 1; gap = gap >> 1) for (var i = 0; i < N; i += gap) if (!seen[i]) { seen[i] = 1; order.push(i); }
  var next = 0, live = 0;
  function pump(){
    while (live < 6 && next < order.length) (function(i){
      live++; var im = new Image();
      im.onload = function(){ frames[i] = im; live--; if (shown < 0 || Math.abs(i - want()) < Math.abs(shown - want())) draw(); pump(); };
      im.onerror = function(){ live--; pump(); };
      im.src = url(i);
    })(order[next++]);
  }
  /* 0-.08 rest, .08-.36 the block comes apart, .36-.86 it hangs open while the light keeps moving, .88-1 it closes */
  var OPEN = Math.round(N * .68);
  function want(){
    var f = cur < .36 ? ease(ramp(.08, .36, cur)) * OPEN : cur < .88 ? OPEN + ramp(.36, .86, cur) * (N - 1 - OPEN) : (1 - ease(ramp(.88, .99, cur))) * OPEN;
    return Math.max(0, Math.min(N - 1, Math.round(f)));
  }
  function draw(){
    var w = want(), best = -1;
    for (var d = 0; d < N && best < 0; d++) { if (frames[w - d]) best = w - d; else if (frames[w + d]) best = w + d; }
    if (best < 0 || best === shown) return;
    shown = best; ctx.drawImage(frames[best], 0, 0, cv.width, cv.height);
  }
  function paint(){
    raf = 0; cur += (target - cur) * .16; if (Math.abs(target - cur) < .0005) cur = target;
    draw();
    var s = cur < .2 ? 0 : cur < .44 ? 1 : cur < .58 ? 2 : cur < .72 ? 3 : cur < .87 ? 4 : 5;
    if (s !== step) { step = s; stage.setAttribute('data-s', s); }
    if (cur !== target) raf = requestAnimationFrame(paint);
  }
  function measure(){
    target = clamp(-track.getBoundingClientRect().top / Math.max(1, track.offsetHeight - window.innerHeight));
    if (!raf) raf = requestAnimationFrame(paint);
  }
  pump(); window.addEventListener('scroll', measure, {passive:true}); window.addEventListener('resize', measure); measure();
})();
