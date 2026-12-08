/* js/apps2.js. ADDED (8 Dec 2026): the walkthrough picker on the app pages. A drop down with
   data-ax-pick="<video id>" swaps that video for the chosen one (file name in the option value). */
(function () {
  document.querySelectorAll('select[data-ax-pick]').forEach(function (sel) {
    var v = document.getElementById(sel.getAttribute('data-ax-pick'));
    if (!v) return;
    sel.addEventListener('change', function () {
      var base = sel.getAttribute('data-ax-base') || '/videos/demos/';
      v.poster = base + sel.value + '.jpg';
      v.src = base + sel.value + '.mp4';
      v.load();
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    });
  });
})();
