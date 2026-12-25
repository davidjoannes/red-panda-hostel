// Red Panda Hostel & Café — availability links, gallery lightbox, rating bars
(function () {
  // ---------- Availability: build each booking site's link from the chosen dates ----------
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function addDays(d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; }

  var OTA = {
    direct: function (a, b, g) {
      return 'https://letsbook.me/booking/redpandahostel?checkin=' + a + '&checkout=' + b + '&adults=' + g + '&children=0';
    },
    booking: function (a, b, g, n) {
      return 'https://www.booking.com/hotel/th/redpanda-hostel-amp-cafe.html?checkin=' + a + '&checkout=' + b + '&group_adults=' + g + '&no_rooms=1&group_children=0';
    },
    agoda: function (a, b, g, n) {
      return 'https://www.agoda.com/partners/partnersearch.aspx?hid=41592561&checkin=' + a + '&los=' + n + '&adults=' + g + '&rooms=1';
    },
    hostelworld: function (a, b, g) {
      return 'https://www.hostelworld.com/hostels/p/329655/red-panda-hostel-and-cafe/?from=' + a + '&to=' + b + '&guests=' + g;
    },
    trip: function (a, b, g) {
      return 'https://www.trip.com/hotels/chiang-mai-hotel-detail-114781917/red-panda-hostel-cafe/?checkIn=' + a + '&checkOut=' + b + '&adult=' + g + '&crn=1';
    },
    hotels: function (a, b, g) {
      return 'https://www.hotels.com/ho3883352320/?chkin=' + a + '&chkout=' + b + '&rm1=a' + g;
    }
  };

  document.querySelectorAll('[data-avail]').forEach(function (box) {
    var inEl = box.querySelector('[name=checkin]');
    var outEl = box.querySelector('[name=checkout]');
    var gEl = box.querySelector('[name=guests]');
    var nightsEl = box.querySelector('[data-nights]');
    var today = new Date(); today.setHours(0, 0, 0, 0);
    inEl.min = iso(today);
    if (!inEl.value) inEl.value = iso(addDays(today, 1));
    if (!outEl.value) outEl.value = iso(addDays(today, 3));

    function update() {
      var a = new Date(inEl.value + 'T00:00:00');
      var b = new Date(outEl.value + 'T00:00:00');
      if (isNaN(a)) { a = addDays(today, 1); inEl.value = iso(a); }
      outEl.min = iso(addDays(a, 1));
      if (isNaN(b) || b <= a) { b = addDays(a, 1); outEl.value = iso(b); }
      var n = Math.round((b - a) / 86400000);
      var g = gEl.value || '1';
      if (nightsEl) nightsEl.textContent = n;
      box.querySelectorAll('[data-nw]').forEach(function (e) { e.textContent = n === 1 ? 'night' : 'nights'; });
      box.querySelectorAll('[data-ota]').forEach(function (link) {
        var f = OTA[link.getAttribute('data-ota')];
        if (f) link.href = f(inEl.value, outEl.value, g, n);
      });
      box.querySelectorAll('[data-direct]').forEach(function (link) { link.href = OTA.direct(inEl.value, outEl.value, g); });
    }
    [inEl, outEl, gEl].forEach(function (el) { el.addEventListener('change', update); el.addEventListener('input', update); });
    update();
  });

  // ---------- Gallery filters ----------
  document.querySelectorAll('[data-filter]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = btn.getAttribute('data-filter');
      document.querySelectorAll('[data-filter]').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      document.querySelectorAll('.gal a').forEach(function (a) {
        a.hidden = !(f === 'all' || (a.getAttribute('data-cat') || '').indexOf(f) > -1);
      });
    });
  });

  // ---------- Lightbox ----------
  var lb = document.createElement('div');
  lb.className = 'lb';
  lb.setAttribute('role', 'dialog');
  lb.setAttribute('aria-modal', 'true');
  lb.innerHTML = '<img alt=""><p class="cap"></p><button class="x" aria-label="Close">×</button><button class="prev" aria-label="Previous">‹</button><button class="next" aria-label="Next">›</button>';
  document.body.appendChild(lb);
  var lbImg = lb.querySelector('img'), lbCap = lb.querySelector('.cap');
  var list = [], idx = 0;
  function show(i) {
    idx = (i + list.length) % list.length;
    var a = list[idx];
    lbImg.src = a.getAttribute('href');
    var alt = a.querySelector('img') ? a.querySelector('img').alt : '';
    lbImg.alt = alt; lbCap.textContent = alt;
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-lb]');
    if (!a) return;
    e.preventDefault();
    var group = a.getAttribute('data-lb');
    list = Array.prototype.filter.call(document.querySelectorAll('[data-lb="' + group + '"]'), function (x) { return !x.hidden; });
    show(list.indexOf(a));
    lb.classList.add('open');
    document.body.style.overflow = 'hidden';
  });
  function close() { lb.classList.remove('open'); document.body.style.overflow = ''; lbImg.src = ''; }
  lb.querySelector('.x').addEventListener('click', close);
  lb.querySelector('.prev').addEventListener('click', function () { show(idx - 1); });
  lb.querySelector('.next').addEventListener('click', function () { show(idx + 1); });
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') show(idx - 1);
    if (e.key === 'ArrowRight') show(idx + 1);
  });

  // ---------- Rating bars fill on scroll ----------
  var fills = document.querySelectorAll('.bar .fill');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.style.width = en.target.getAttribute('data-w'); io.unobserve(en.target); }
      });
    }, { threshold: 0.4 });
    fills.forEach(function (f) { io.observe(f); });
  } else {
    fills.forEach(function (f) { f.style.width = f.getAttribute('data-w'); });
  }

  // The floating Book button shows only once the booking box has scrolled out of view above
  var fab = document.querySelector('.book-fab');
  var box = document.querySelector('#book');
  if (fab && box) {
    var onScroll = function () { document.body.classList.toggle('no-fab', box.getBoundingClientRect().bottom > 0); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
})();

// Booking bar: "Check rates" opens the list of booking sites with the dates filled in
(function () {
  var wrap = document.querySelector('[data-rates]');
  if (!wrap) return;
  function open() { wrap.hidden = false; document.body.style.overflow = 'hidden'; var x = wrap.querySelector('[data-close-rates]'); if (x) x.focus(); }
  function close() { wrap.hidden = true; document.body.style.overflow = ''; }
  document.querySelectorAll('[data-open-rates]').forEach(function (b) { b.addEventListener('click', open); });
  wrap.addEventListener('click', function (e) { if (e.target === wrap || e.target.closest('[data-close-rates]')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !wrap.hidden) close(); });
})();
