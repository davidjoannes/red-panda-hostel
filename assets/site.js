// Red Panda Hostel — language toggle and highlighter animation
(function () {
  var root = document.documentElement;
  function getSaved() { try { return localStorage.getItem('rph-lang'); } catch (e) { return null; } }
  function save(l) { try { localStorage.setItem('rph-lang', l); } catch (e) {} }

  var LANGS = ['en', 'th', 'zh'];
  function detect() {
    var list = (navigator.languages || [navigator.language || '']).map(function (x) { return String(x).toLowerCase(); });
    for (var i = 0; i < list.length; i++) {
      if (list[i].indexOf('zh') === 0) return 'zh';
      if (list[i].indexOf('th') === 0) return 'th';
      if (list[i].indexOf('en') === 0) return 'en';
    }
    return 'en';
  }
  var saved = getSaved();
  var lang = LANGS.indexOf(saved) >= 0 ? saved : detect();
  var htmlLang = { en: 'en', th: 'th', zh: 'zh-Hans' };
  function apply(l) {
    lang = l;
    root.setAttribute('data-lang', l);
    root.setAttribute('lang', htmlLang[l]);
    document.querySelectorAll('.lang-sw button').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-l') === l ? 'true' : 'false');
    });
    document.dispatchEvent(new CustomEvent('fc:lang', { detail: l }));
  }
  window.fcLang = function () { return lang; };
  apply(lang);

  document.addEventListener('click', function (e) {
    var b = e.target.closest('.lang-sw button');
    if (b) { var next = b.getAttribute('data-l'); save(next); apply(next); }
  });

  // Mobile menu
  document.addEventListener('click', function (e) {
    var m = e.target.closest('.menu-btn');
    if (!m) {
      // Tap anywhere outside the open menu to close it
      document.querySelectorAll('.site-header.menu-open').forEach(function (h) {
        if (!e.target.closest('.nav')) { h.classList.remove('menu-open'); h.querySelector('.menu-btn').setAttribute('aria-expanded', 'false'); }
      });
      return;
    }
    var h = m.closest('.site-header');
    var open = h.classList.toggle('menu-open');
    m.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('.site-header.menu-open').forEach(function (h) {
      h.classList.remove('menu-open'); h.querySelector('.menu-btn').setAttribute('aria-expanded', 'false');
    });
  });

  // Sweep the yellow highlighter when a highlighted word scrolls into view
  var hls = document.querySelectorAll('.hl');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('on'); io.unobserve(en.target); } });
    }, { threshold: 0.6 });
    hls.forEach(function (h) { io.observe(h); });
  } else {
    hls.forEach(function (h) { h.classList.add('on'); });
  }
})();
