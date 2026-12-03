/* js/store-merch.js: Totality
 * ADDED (3 Dec 2026, Taj: "Our big profit is from whatever we sell on our store"): Totality gear and
 * gym equipment on store.html. Products, prices and real photos come from the merch-public function
 * (Totality's own listings, set up in Super Admin). Buy goes to Stripe Checkout through merch-checkout;
 * on the way back merch-confirm checks the payment with Stripe. Closed until the store is switched on.
 */
(function () {
  var API = 'https://spqazfyxxhzizbtmxklr.supabase.co/functions/v1/';
  var gear = document.getElementById('gear-list');
  var kit = document.getElementById('equipment-list');
  if (!gear || !kit) return;
  // CHANGED (4 Dec 2026, Taj: "I want us to have all the items"): hundreds of items now, so a Style
  // filter (designs or logo), item counts in the dropdowns and 24 at a time with Show more.
  var PAGE = 24;
  var state = { live: false, products: [], gearGroup: 'all', gearStyle: 'all', limit: PAGE };

  var ORDER = ['XXS', 'XS', 'S', 'S/M', 'M', 'M/L', 'L', 'L/XL', 'XL', '2XL', 'XXL', '3XL', '4XL', '5XL', '6XL'];
  function sortSizes(a) { return a.slice().sort(function (x, y) { var i = ORDER.indexOf(String(x).toUpperCase()), j = ORDER.indexOf(String(y).toUpperCase()); return (i < 0 ? 99 : i) - (j < 0 ? 99 : j); }); }
  function aud(c) { var v = (c || 0) / 100; return 'A$' + (Number.isInteger(v) ? v : v.toFixed(2)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (m) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]; }); }
  function el(html) { var t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstChild; }

  function card(p) {
    var colours = (p.colours || []).length > 1 ? '<p class="merch-colours">' + p.colours.length + ' colours</p>' : '';
    var node = el('<article class="card merch-card">' +
      '<button class="merch-pic" type="button" aria-label="See ' + esc(p.title) + '"><img src="' + esc(p.image) + '" alt="' + esc(p.title) + '" loading="lazy" width="600" height="600"></button>' +
      '<h3>' + esc(p.title) + '</h3>' + colours +
      '<p class="merch-ships">' + esc(p.ships) + '</p>' +
      '<div class="prog-buy"><span class="prog-price">' + aud(p.price_cents) + '</span>' +
      '<button class="btn btn--primary btn--sm" type="button">' + (state.live ? 'Choose' : 'See it') + '</button></div></article>');
    node.querySelectorAll('button').forEach(function (b) { b.addEventListener('click', function () { openItem(p); }); });
    return node;
  }

  function render() {
    // Designs first, then the logo range; each in the order it was added.
    var apparel = state.products.filter(function (p) { return p.kind === 'logo'; })
      .map(function (p, i) { return { p: p, i: i }; })
      .sort(function (a, b) { return (b.p.design ? 1 : 0) - (a.p.design ? 1 : 0) || a.i - b.i; })
      .map(function (x) { return x.p; });
    var gearItems = state.products.filter(function (p) { return p.kind !== 'logo'; });
    var styled = apparel.filter(function (p) { return state.gearStyle === 'all' || (state.gearStyle === 'design' ? p.design : !p.design); });
    var counts = {}; styled.forEach(function (p) { counts[p.group] = (counts[p.group] || 0) + 1; });
    var sel = document.getElementById('gear-group');
    if (sel) {
      var keep = state.gearGroup;
      sel.innerHTML = '<option value="all">All gear (' + styled.length + ')</option>' + Object.keys(counts).sort(function (a, b) { return counts[b] - counts[a]; }).map(function (g) { return '<option value="' + esc(g) + '">' + esc(g) + ' (' + counts[g] + ')</option>'; }).join('');
      if (keep !== 'all' && !counts[keep]) { keep = 'all'; state.gearGroup = 'all'; }
      sel.value = keep;
    }
    var shown = styled.filter(function (p) { return state.gearGroup === 'all' || p.group === state.gearGroup; });
    gear.innerHTML = ''; kit.innerHTML = '';
    shown.slice(0, state.limit).forEach(function (p) { gear.appendChild(card(p)); });
    var more = document.getElementById('gear-more');
    if (more) { more.hidden = shown.length <= state.limit; more.textContent = 'Show more (' + (shown.length - Math.min(shown.length, state.limit)) + ' more)'; }
    var count = document.getElementById('gear-count');
    if (count) count.textContent = shown.length ? 'Showing ' + Math.min(shown.length, state.limit) + ' of ' + shown.length : '';
    gearItems.forEach(function (p) { kit.appendChild(card(p)); });
    if (!shown.length) gear.appendChild(el('<p class="store-note">Nothing here yet.</p>'));
    if (!gearItems.length) kit.appendChild(el('<p class="store-note">Nothing here yet.</p>'));
    document.querySelectorAll('[data-merch-soon]').forEach(function (n) { n.hidden = state.live; });
  }

  // ── Product dialog ──────────────────────────────────────────────────────────
  var dlg = document.getElementById('merch-dialog');
  function openItem(p) {
    if (!dlg) return;
    var colour = (p.colours[0] || {}).name || null, size = null, qty = 1;
    function variantsFor() { return p.variants.filter(function (v) { return !colour || !v.colour || v.colour === colour; }); }
    function sizes() { var s = []; variantsFor().forEach(function (v) { if (v.size && s.indexOf(v.size) < 0) s.push(v.size); }); return sortSizes(s); }
    function draw() {
      var c = p.colours.filter(function (x) { return x.name === colour; })[0];
      var pic = (c && c.image) || p.image;
      var sz = sizes();
      var variant = variantsFor().filter(function (v) { return !sz.length || v.size === size; })[0];
      var ready = state.live && variant && (!sz.length || size);
      dlg.querySelector('.merch-dlg-body').innerHTML =
        '<img class="merch-dlg-pic" src="' + esc(pic) + '" alt="' + esc(p.title) + '">' +
        '<div class="merch-dlg-info"><h2>' + esc(p.title) + '</h2><p class="prog-price">' + aud(p.price_cents) + '</p>' +
        (p.description ? '<p>' + esc(p.description) + '</p>' : '') +
        (p.colours.length > 1 ? '<label class="merch-label">Colour: ' + esc(colour) + '</label><div class="merch-swatches">' + p.colours.map(function (x) { return '<button type="button" class="merch-swatch' + (x.name === colour ? ' is-on' : '') + '" data-colour="' + esc(x.name) + '" style="background:' + esc(x.code || '#ddd') + '" aria-label="' + esc(x.name) + '" aria-pressed="' + (x.name === colour) + '"></button>'; }).join('') + '</div>' : '') +
        (sz.length ? '<label class="merch-label" for="merch-size">Size</label><select id="merch-size" class="input"><option value="">Pick a size</option>' + sz.map(function (s) { return '<option' + (s === size ? ' selected' : '') + '>' + esc(s) + '</option>'; }).join('') + '</select>' : '') +
        '<label class="merch-label" for="merch-qty">How many</label><select id="merch-qty" class="input">' + [1, 2, 3, 4, 5].map(function (n) { return '<option' + (n === qty ? ' selected' : '') + '>' + n + '</option>'; }).join('') + '</select>' +
        '<p class="merch-ships">' + esc(p.ships) + (p.kind === 'logo' ? '. Postage is added at checkout.' : '') + '</p>' +
        '<button type="button" class="btn btn--primary merch-buy"' + (ready ? '' : ' disabled') + '>' + (!state.live ? 'Opening soon' : (sz.length && !size) ? 'Pick a size' : 'Buy for ' + aud(p.price_cents * qty)) + '</button>' +
        '<p class="merch-small">Delivered in Australia. Payments by Stripe.</p></div>';
      dlg.querySelectorAll('.merch-swatch').forEach(function (b) { b.addEventListener('click', function () { colour = b.getAttribute('data-colour'); draw(); }); });
      var s1 = dlg.querySelector('#merch-size'); if (s1) s1.addEventListener('change', function () { size = s1.value || null; draw(); });
      var q1 = dlg.querySelector('#merch-qty'); if (q1) q1.addEventListener('change', function () { qty = Number(q1.value) || 1; draw(); });
      var buy = dlg.querySelector('.merch-buy');
      if (buy && ready) buy.addEventListener('click', function () { checkout(p, variant, qty, buy); });
    }
    draw();
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }
  if (dlg) dlg.querySelector('.merch-dlg-close').addEventListener('click', function () { dlg.close ? dlg.close() : dlg.removeAttribute('open'); });

  function checkout(p, variant, qty, btn) {
    btn.disabled = true; btn.textContent = 'Opening checkout';
    var here = location.origin + location.pathname;
    fetch(API + 'merch-checkout', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ listing_id: p.id, variant_id: String(variant.id), quantity: qty, success_url: here + '?paid=1#gear', cancel_url: here + '#gear' }) })
      .then(function (r) { return r.json(); })
      .then(function (d) { if (d && d.url) location.href = d.url; else throw new Error((d && d.error) || 'Could not start checkout'); })
      .catch(function (e) { btn.disabled = false; btn.textContent = 'Try again'; var n = btn.parentNode.querySelector('.merch-small'); if (n) n.textContent = e.message; });
  }

  // ── Back from Stripe ────────────────────────────────────────────────────────
  var q = new URLSearchParams(location.search);
  var sid = q.get('merch_session');
  if (sid) {
    var note = document.getElementById('merch-paid');
    fetch(API + 'merch-confirm', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ session_id: sid }) })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (!note) return;
        note.hidden = false;
        note.textContent = d && d.status && d.status !== 'pending' ? 'Paid, thank you. Your order ' + (d.ref || '') + ' is being prepared and we will email you when it ships.' : 'We are checking your payment. You will get an email from Stripe when it goes through.';
      })
      .catch(function () {});
  }

  var gsel = document.getElementById('gear-group');
  if (gsel) gsel.addEventListener('change', function () { state.gearGroup = gsel.value; state.limit = PAGE; render(); });
  var ssel = document.getElementById('gear-style');
  if (ssel) ssel.addEventListener('change', function () { state.gearStyle = ssel.value; state.limit = PAGE; render(); });
  var gmore = document.getElementById('gear-more');
  if (gmore) gmore.addEventListener('click', function () { state.limit += PAGE; render(); });

  // ADDED (4 Dec 2026, Taj): Totality's own gear and equipment stay hidden (sections, jump links and the
  // hero words) until the merch store switch is on. Programmes are always shown.
  function showSections() {
    document.querySelectorAll('[data-merch-section]').forEach(function (n) { n.hidden = !state.live; });
    if (state.live) document.querySelectorAll('[data-live-text]').forEach(function (n) { n.textContent = n.getAttribute('data-live-text'); });
  }

  fetch(API + 'merch-public?seller=totality')
    .then(function (r) { return r.json(); })
    .then(function (d) { state.live = !!d.live; state.products = d.products || []; showSections(); render(); })
    .catch(function () { /* the static note stays */ });
})();
