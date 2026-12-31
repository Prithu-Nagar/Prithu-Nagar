/* Portfolio front-end: theme, scroll reveal, stat counters, live service status.
   Vanilla JS, no dependencies. */

/* ---------- Theme ---------- */
(function () {
  var root = document.documentElement;
  var btn = document.getElementById('theme-toggle');
  if (!btn) return;

  function icon(theme) {
    var s = btn.querySelector('span');
    if (s) s.textContent = theme === 'dark' ? '☀️' : '🌙';
  }

  function apply(theme) {
    root.setAttribute('data-theme', theme);
    localStorage.setItem('pn-theme', theme);
    icon(theme);
  }

  btn.addEventListener('click', function () {
    apply(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
  });
  icon(root.getAttribute('data-theme') || 'dark');
})();

/* ---------- Mobile nav toggle ---------- */
(function () {
  var btn = document.getElementById('nav-toggle');
  var nav = document.getElementById('site-nav');
  if (!btn || !nav) return;
  btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', String(open));
  });
  // Close the menu when a link is chosen (mobile).
  nav.addEventListener('click', function (e) {
    if (e.target.closest('a') && nav.classList.contains('open')) {
      nav.classList.remove('open');
      btn.setAttribute('aria-expanded', 'false');
    }
  });
})();

/* ---------- Scroll reveal ---------- */
(function () {
  var els = document.querySelectorAll('.reveal');
  if (!els.length) return;
  if (!('IntersectionObserver' in window)) {
    els.forEach(function (el) { el.classList.add('visible'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) {
        e.target.classList.add('visible');
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.12 });
  els.forEach(function (el) { io.observe(el); });
})();

/* ---------- Animated stat counters ---------- */
(function () {
  var nums = document.querySelectorAll('.stat-num[data-count]');
  if (!nums.length) return;

  function finish(el) {
    el.textContent = parseInt(el.dataset.count, 10) || 0;
  }

  // Reduced motion: show final values immediately, no animation.
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduced) {
    nums.forEach(finish);
    return;
  }

  function animate(el) {
    var target = parseInt(el.dataset.count, 10) || 0;
    if (!('requestAnimationFrame' in window)) { finish(el); return; }
    var start = null, dur = 900;
    function step(ts) {
      if (!start) start = ts;
      var t = Math.min(1, (ts - start) / dur);
      el.textContent = Math.round(target * t);
      if (t < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  if (!('IntersectionObserver' in window)) {
    nums.forEach(animate);
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { animate(e.target); io.unobserve(e.target); }
    });
  }, { threshold: 0.4 });
  nums.forEach(function (n) { io.observe(n); });
})();

/* ---------- Live service status dot (arcade on Render) ---------- */
(function () {
  var markers = document.querySelectorAll('[data-health]');
  if (!markers.length) return;

  markers.forEach(function (marker) {
    var url = marker.dataset.health;
    var dot = marker.querySelector('.status-dot');
    var text = marker.querySelector('.status-text');

    function markOk() {
      dot && dot.classList.add('ok');
      text && (text.textContent = 'live on Render');
    }

    function markDown() {
      dot && dot.classList.add('down');
      text && (text.textContent = 'render down (cold start?)');
    }

    fetch(url, { mode: 'no-cors' })
      .then(
        markOk,
        function () {
          setTimeout(function () {
            fetch(url, { mode: 'no-cors' }).then(markOk, markDown);
          }, 8000);
        },
      );
  });
})();
