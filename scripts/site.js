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
