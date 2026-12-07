/* Totality website widgets. ADDED (8 Dec 2026).
   Put <div data-totality="timetable" data-id="YOUR_ID"></div> (or "join" or "enquire") where you want
   it, and this script once on the page. Each one is a small frame that sizes itself to fit. */
(function () {
  var ORIGIN = 'https://totality360.com.au';
  var frames = [];
  function mount(el) {
    if (el.getAttribute('data-totality-ready')) return;
    var kind = el.getAttribute('data-totality'), id = el.getAttribute('data-id');
    if (!kind || !id) return;
    el.setAttribute('data-totality-ready', '1');
    var f = document.createElement('iframe');
    f.src = ORIGIN + '/widgets/w.html?kind=' + encodeURIComponent(kind) + '&id=' + encodeURIComponent(id);
    f.title = kind === 'join' ? 'Memberships' : kind === 'enquire' ? 'Enquiry form' : 'Class timetable';
    f.loading = 'lazy';
    f.style.cssText = 'width:100%;border:0;display:block;min-height:120px;background:transparent';
    el.appendChild(f);
    frames.push(f);
  }
  function scan() { var els = document.querySelectorAll('[data-totality]'); for (var i = 0; i < els.length; i++) mount(els[i]); }
  window.addEventListener('message', function (e) {
    if (e.origin !== ORIGIN || !e.data || e.data.totality !== 'height') return;
    for (var i = 0; i < frames.length; i++) if (frames[i].contentWindow === e.source) frames[i].style.height = Math.ceil(e.data.h) + 'px';
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan); else scan();
})();
