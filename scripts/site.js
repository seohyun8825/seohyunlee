// Seohyun Lee — site interactions (no dependencies)
(function () {
  'use strict';
  var doc = document.documentElement;
  doc.classList.add('js');
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Footer year
  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  // Header state
  function onScroll() { doc.classList.toggle('scrolled', window.scrollY > 24); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Reveal on scroll
  var reveals = [].slice.call(document.querySelectorAll('.reveal'));
  if ('IntersectionObserver' in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }

  // Cursor spotlight on cards
  document.addEventListener('pointermove', function (ev) {
    var card = ev.target.closest && ev.target.closest('.card');
    if (!card) return;
    var r = card.getBoundingClientRect();
    card.style.setProperty('--mx', (ev.clientX - r.left) + 'px');
    card.style.setProperty('--my', (ev.clientY - r.top) + 'px');
  }, { passive: true });

  // Constellation background
  (function () {
    var canvas = document.getElementById('bg');
    if (!canvas || reduceMotion) return;
    var ctx = canvas.getContext('2d');
    var w, h, ratio, pts = [], mouse = { x: -9999, y: -9999 }, running = true;
    function resize() {
      ratio = Math.min(window.devicePixelRatio || 1, 2);
      w = window.innerWidth; h = window.innerHeight;
      canvas.width = Math.floor(w * ratio); canvas.height = Math.floor(h * ratio);
      ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
      var n = Math.max(28, Math.min(80, Math.round(w * h / 26000)));
      pts = [];
      for (var i = 0; i < n; i++) {
        pts.push({ x: Math.random() * w, y: Math.random() * h, vx: (Math.random() - 0.5) * 0.22, vy: (Math.random() - 0.5) * 0.22, r: 0.7 + Math.random() * 1.5, mint: Math.random() > 0.55 });
      }
    }
    window.addEventListener('resize', resize, { passive: true });
    window.addEventListener('pointermove', function (e) { mouse.x = e.clientX; mouse.y = e.clientY; }, { passive: true });
    document.addEventListener('visibilitychange', function () { running = !document.hidden; if (running) requestAnimationFrame(step); });
    resize();
    function step() {
      if (!running) return;
      ctx.clearRect(0, 0, w, h);
      var i, j, a, b, dx, dy, d;
      for (i = 0; i < pts.length; i++) {
        a = pts[i];
        a.x += a.vx; a.y += a.vy;
        if (a.x < -20) a.x = w + 20; else if (a.x > w + 20) a.x = -20;
        if (a.y < -20) a.y = h + 20; else if (a.y > h + 20) a.y = -20;
        ctx.fillStyle = a.mint ? 'rgba(46,230,197,0.55)' : 'rgba(170,155,255,0.55)';
        ctx.beginPath(); ctx.arc(a.x, a.y, a.r, 0, 6.283); ctx.fill();
        for (j = i + 1; j < pts.length; j++) {
          b = pts[j]; dx = a.x - b.x; dy = a.y - b.y; d = dx * dx + dy * dy;
          if (d < 17000) {
            ctx.strokeStyle = 'rgba(160,150,255,' + (0.11 * (1 - d / 17000)).toFixed(3) + ')';
            ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
          }
        }
        dx = a.x - mouse.x; dy = a.y - mouse.y; d = dx * dx + dy * dy;
        if (d < 36000) {
          ctx.strokeStyle = 'rgba(46,230,197,' + (0.3 * (1 - d / 36000)).toFixed(3) + ')';
          ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(mouse.x, mouse.y); ctx.stroke();
        }
      }
      requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  })();

  // Publication filters
  (function () {
    var chips = [].slice.call(document.querySelectorAll('.chip[data-filter]'));
    if (!chips.length) return;
    var pubs = [].slice.call(document.querySelectorAll('.pub[data-tags]'));
    var groups = [].slice.call(document.querySelectorAll('.group'));
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        var f = chip.getAttribute('data-filter');
        chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c === chip)); });
        pubs.forEach(function (p) {
          var show = f === 'all' || (' ' + p.getAttribute('data-tags') + ' ').indexOf(' ' + f + ' ') > -1;
          p.classList.toggle('is-hidden', !show);
          if (show) p.classList.add('in');
        });
        groups.forEach(function (g) {
          g.classList.toggle('is-hidden', !g.querySelector('.pub:not(.is-hidden)'));
        });
      });
    });
  })();

  // Figure slideshows
  [].slice.call(document.querySelectorAll('[data-slides]')).forEach(function (box) {
    var slides = box.querySelectorAll('.slide');
    if (slides.length < 2 || reduceMotion) return;
    var i = 0;
    setInterval(function () {
      slides[i].classList.remove('active');
      i = (i + 1) % slides.length;
      slides[i].classList.add('active');
    }, 3200);
  });

  // Lightbox
  (function () {
    var triggers = [].slice.call(document.querySelectorAll('[data-zoom]'));
    if (!triggers.length) return;
    var box = document.createElement('div');
    box.className = 'lightbox';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.setAttribute('aria-label', 'Enlarged figure');
    box.innerHTML = '<button class="close" aria-label="Close">&times;</button><figure><img alt="" /><figcaption></figcaption></figure>';
    document.body.appendChild(box);
    var img = box.querySelector('img'), cap = box.querySelector('figcaption'), last = null;
    function open(t) {
      var src = t.querySelector('.slide.active') || t.querySelector('img');
      if (!src) return;
      last = t;
      img.src = src.currentSrc || src.src;
      img.alt = src.alt || '';
      img.style.background = t.classList.contains('dark') ? '#0d0712' : '#fff';
      cap.textContent = t.getAttribute('data-caption') || src.alt || '';
      box.classList.add('open');
      box.querySelector('.close').focus();
    }
    function close() { box.classList.remove('open'); if (last) last.focus(); }
    triggers.forEach(function (t) { t.addEventListener('click', function () { open(t); }); });
    box.addEventListener('click', close);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && box.classList.contains('open')) close(); });
  })();

  // Background music (off by default; plays only after the toggle is clicked)
  (function () {
    var audio = document.getElementById('bg-audio');
    var toggle = document.getElementById('audio-toggle');
    if (!audio || !toggle) return;
    var enabled = false, raf = null, TARGET = 0.5, FADE = 1200;
    function ui() {
      toggle.classList.toggle('on', enabled);
      toggle.classList.toggle('off', !enabled);
      toggle.setAttribute('aria-pressed', String(enabled));
    }
    function fadeIn() {
      var start = performance.now();
      (function tick(t) {
        var k = Math.min(1, (t - start) / FADE);
        audio.volume = TARGET * k * (2 - k);
        if (k < 1 && enabled) raf = requestAnimationFrame(tick);
      })(start);
    }
    audio.muted = true;
    ui();
    toggle.addEventListener('click', function () {
      enabled = !enabled;
      if (raf) cancelAnimationFrame(raf);
      if (enabled) {
        audio.muted = false; audio.volume = 0;
        var p = audio.play();
        if (p && p.then) p.then(fadeIn).catch(function () { enabled = false; ui(); });
        else fadeIn();
      } else {
        audio.pause(); audio.muted = true;
      }
      ui();
    });
  })();
})();
