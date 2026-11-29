#!/usr/bin/env python3
"""Builds the programme shop: programmes.html and a Learn more page for each programme,
programmes/<key>.html, from data/programmes.json and data/programme_versions.json.

CHANGED (29 Nov 2026, Taj: "stop writing like a robot ... see how Jeff Nippard or Athlean-X write",
"each one should have a learn more part", "the program filtering is terrible and it was meant to
have a help me pick part like with the Totality pricing"): coach voice copy, filters by goal, kit
and days, a Help me pick form, and a Learn more page per programme with a week you can build by
days and level. data/programme_versions.json comes from tools/import_programme_data.py.

Each programme is a zip of PDFs and spreadsheets (every version: days a week x level), sold for
A$29.99 through a Stripe payment link. After paying, Stripe sends the buyer to
/programmes/thanks.html, which asks the guide-delivery edge function (Livewell Supabase) for a
download link. The same function emails a 7 day link from the Stripe webhook.

The shared header and footer are filled in afterwards by tools/apply_chrome.py.

Usage: python3 tools/build_programmes_page.py && python3 tools/apply_chrome.py programmes.html programmes/*.html
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "programmes.json").read_text())
VERS = json.loads((ROOT / "data" / "programme_versions.json").read_text())
SITE = "https://totality360.com.au"
URL = f"{SITE}/programmes.html"
e = html.escape

PRICE = DATA["price"]                       # "A$29.99"
AMOUNT = PRICE.replace("A$", "")
ITEMS = [dict(i, group=g["id"]) for g in DATA["groups"] for i in g["items"]]
BY_KEY = {i["key"]: i for i in ITEMS}
LEVELS = ["Beginner", "Intermediate", "Advanced"]
KIT_ID = {"Full gym": "gym", "Dumbbells": "dumbbells", "No equipment": "none", "Bars and rings": "bars", "Kettlebells": "kettlebells"}
WEEKDAY = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
# Which weekdays the sessions fall on, the same as the PDFs (Livewell scripts/programme-files/build.py).
DAY_LAYOUT = {1: [1], 2: [1, 4], 3: [1, 3, 5], 4: [1, 2, 4, 5], 5: [1, 2, 3, 5, 6], 6: [1, 2, 3, 4, 5, 6], 7: [1, 2, 3, 4, 5, 6, 7]}

TITLE = "Training programmes to download: PDFs and spreadsheets"
DESC = (f"{len(ITEMS)} training programmes for muscle, strength, fat loss and sport. Every version from 2 to 6 days "
        f"a week, Beginner to Advanced, as a PDF and a spreadsheet. {PRICE} each, paid once.")

PIXEL = """<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '3550080485153029');
fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id=3550080485153029&ev=PageView&noscript=1"
/></noscript>
<!-- End Meta Pixel Code -->"""

FAQ = [
    ("Which programme should I pick?",
     "Use Help me pick at the top of this page. As a rough guide: for size, Push Pull Legs, Upper Lower or New School "
     "Bodybuilding. For strength, Strength, Powerlifting or Powerbuilding. To lean out, Lean and Fit, Dumbbell Burn or "
     "Bodyweight Burn. Muscle and strength together, Upper Lower or Powerbuilding. Building muscle while you lose fat, "
     "Full Body or Upper Lower with a small calorie deficit. New to lifting? Full Body at Beginner."),
    ("Which level am I?",
     "Beginner if you're new to lifting or coming back after a long break. Intermediate if you've trained consistently "
     "for about 6 months to 2 years. Advanced after that. You get all three, so you can move up without paying again."),
    ("How do I get my programme?",
     "Pay with Stripe and you come straight back to your download button. We also email you a link to the same page. "
     "It's a zip with a PDF and a spreadsheet for every version."),
    ("How many times can I download it?",
     "3 times per purchase. Each download uses one, and your download page shows how many you have left, so save the "
     "zip to your phone or computer the first time. Your copy has your email and order number on every page and is "
     "for your use only. If you run out, email admintotality@gmail.com from the email you paid with."),
    ("How long does each one run?",
     "Most run 8 weeks at Beginner and Advanced and 10 at Intermediate. Advanced Powerlifting, Olympic Lifting, "
     "Strongman, Street Lifting and Strength, and Gymnastics and Calisthenics from Intermediate, run 12 weeks, as they "
     "need longer to build and peak. Each one runs in blocks and finishes with a lighter week, so you recover before "
     "your next programme."),
    ("Do I need a gym?",
     "No. The home programmes use dumbbells and a bench, kettlebells, a pull-up bar, or nothing at all. Every "
     "exercise also has two swaps, often with less kit."),
    ("Will the spreadsheets work on my phone?",
     "Yes. They open in Excel, Google Sheets and Numbers. On an iPhone, open the zip in the Files app first."),
    ("I lost my download link",
     "Use the link in the email we sent you: it opens your download page while you have downloads left. Otherwise "
     "write to admintotality@gmail.com from the email you paid with."),
    ("Can I get a refund?",
     "The download is yours as soon as you pay, so purchases are generally non-refundable. If a file doesn't work or "
     "you were charged twice, email admintotality@gmail.com and we'll fix it or refund you. Nothing here limits your "
     "rights under the Australian Consumer Law. Sold by Totality 360 Pty Ltd (ABN 58 698 902 975)."),
]


def page_url(i):
    return f"/programmes/{i['key']}.html"


def minutes_range(k):
    ms = [v["m"] for v in VERS[k]["versions"]]
    return min(ms), max(ms)


def days_text(days):
    if len(days) == 1:
        return f"{days[0]} days a week"
    if len(days) == 2:
        return f"{days[0]} or {days[1]} days a week"
    return f"{days[0]} to {days[-1]} days a week"


def weeks_text(k):
    ws = sorted({v["w"] for v in VERS[k]["versions"]})
    return f"{ws[0]} weeks" if len(ws) == 1 else f"{ws[0]} to {ws[-1]} weeks"


def head(title, desc, url, image, extra_css, schema_blocks):
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
{PIXEL}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Totality 360">
<meta property="og:locale" content="en_AU">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{image}">
<link rel="icon" href="/favicon-96.png" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/favicon-180.png">
<!-- Built by tools/build_programmes_page.py from data/programmes.json. Edit those, not this file. -->
<!-- chrome:head -->
<!-- /chrome:head -->
<link rel="stylesheet" href="/css/site.css">
{schema_blocks}
<style>
/* Training red */
body[data-brand="training"] {{ --accent: #D92B2B; --accent-strong: #D92B2B; --accent-ink: #B32020; --accent-tint: #FCEBEA; --accent-tint-2: #F5C9C6; }}
body[data-brand="training"] p.kicker {{ color: #B32020 !important; }}
.pg-hero {{ display: grid; grid-template-columns: 1fr 1.05fr; gap: var(--s-7); align-items: center; }}
.pg-hero > * {{ min-width: 0; }}
.pg-hero h1 {{ max-width: 16ch; }}
.pg-facts {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: var(--s-5); padding: 0; list-style: none; }}
.pg-facts li {{ padding: 8px 12px; border-radius: 12px; background: #fff; border: 1.5px solid var(--line); font-weight: 700; font-size: var(--fs-sm); }}
.pg-shot {{ margin: 0; position: relative; }}
.pg-shot img {{ display: block; width: 100%; height: auto; border-radius: 10px; box-shadow: 0 18px 44px rgba(39,38,38,0.20); border: 1px solid var(--line); }}
.pg-shot .pg-back {{ width: 78%; }}
.pg-shot .pg-front {{ width: 78%; margin: -46% 0 0 auto; position: relative; }}
.pg-peek {{ display: grid; gap: var(--s-5); grid-template-columns: repeat(3, minmax(0, 1fr)); }}
.pg-peek figure {{ margin: 0; min-width: 0; }}
.pg-peek img {{ display: block; width: 100%; height: auto; border-radius: 8px; border: 1px solid var(--line); box-shadow: var(--shadow); }}
.pg-peek figcaption {{ margin-top: var(--s-3); font-size: var(--fs-sm); color: var(--ink-2); }}
.pg-peek figcaption b {{ display: block; color: var(--ink); }}
.prog h3 {{ font-size: 1.25rem; }}
main .section .prog h3 a, .prog h3 a {{ color: var(--ink) !important; text-decoration: none; }}
main .section .prog h3 a:hover {{ color: var(--accent-ink) !important; }}
.prog-tags {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.prog .pill, .pd-goal {{ background: var(--accent-tint); color: var(--accent-ink); padding: 6px 10px; border-radius: 999px; }}
.prog .pill--quiet {{ background: var(--surface); color: var(--ink-2); }}
.prog-buy {{ display: flex; align-items: center; justify-content: space-between; gap: var(--s-3); flex-wrap: wrap; }}
.prog-price {{ font-family: var(--font-display); font-weight: 700; font-size: 1.25rem; }}
.prog-btns {{ display: flex; gap: 8px; }}
/* ADDED (29 Nov 2026, Taj: "Make sure people know very visibly they get 3 downloads") */
.dl3 {{ display: inline-flex; align-items: center; gap: 8px; background: var(--accent-tint); color: var(--accent-ink); border: 1.5px solid var(--accent); border-radius: 999px; padding: 6px 14px 6px 8px; font-weight: 700; font-size: var(--fs-sm); line-height: 1.3; max-width: 100%; }}
.dl3 b {{ display: inline-grid; place-items: center; min-width: 26px; height: 26px; border-radius: 999px; background: var(--accent); color: #fff; font-size: 0.95rem; }}
.dl3-wrap {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px 12px; margin-top: var(--s-4); }}
.dl3-wrap .small {{ margin: 0; }}
.prog-dl {{ display: block; font-size: var(--fs-xs); font-weight: 700; color: var(--accent-ink); }}
.pg-app {{ display: grid; grid-template-columns: 1.3fr 1fr; gap: var(--s-6); align-items: center; }}
.pg-app > * {{ min-width: 0; }}
.pg-app img {{ display: block; width: 100%; max-width: 260px; height: auto; margin-inline: auto; border-radius: 20px; box-shadow: var(--shadow-lg); }}
.chips {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.chip {{ min-height: 44px; padding: 8px 16px; border-radius: 999px; border: 1.5px solid var(--line); background: #fff; color: var(--ink); font: inherit; font-weight: 700; font-size: var(--fs-sm); cursor: pointer; }}
.chip:hover {{ border-color: var(--accent); }}
.chip[aria-pressed="true"], .chip:has(input:checked) {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
.chip input {{ position: absolute; opacity: 0; pointer-events: none; }}
label.chip {{ display: inline-flex; align-items: center; position: relative; }}
label.chip:focus-within {{ outline: 3px solid var(--accent-tint-2); outline-offset: 2px; }}
.prog[hidden], .pf-empty[hidden], .pf-note[hidden], .pk [hidden], #pdFail[hidden] {{ display: none !important; }}
{extra_css}
@media (max-width: 960px) {{ .pg-peek {{ grid-template-columns: 1fr 1fr; }} }}
@media (max-width: 860px) {{ .pg-hero, .pg-app {{ grid-template-columns: 1fr; gap: var(--s-6); }} }}
@media (max-width: 600px) {{ .pg-peek {{ grid-template-columns: 1fr; }} }}
</style>
<link rel="stylesheet" href="/css/hybrid.css?v=5">
</head>
<body data-brand="training">
<!-- chrome:header -->
<!-- /chrome:header -->
<main id="main">
"""


FOOT = """</main>
<!-- chrome:footer -->
<!-- /chrome:footer -->
<script src="/js/nav.js" defer></script>
</body>
</html>
"""


def jsonld(*blocks):
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(s, indent=1, ensure_ascii=False)}\n</script>' for s in blocks)


# ---------------------------------------------------------------------------------------------
# The shop page
# ---------------------------------------------------------------------------------------------

MAIN_CSS = """
.pk {{ gap: var(--s-5); }}
.pk fieldset {{ border: 0; padding: 0; margin: 0; min-width: 0; }}
.pk legend, .pk .label {{ font-weight: 700; margin-bottom: var(--s-3); }}
.pk select {{ max-width: 100%; }}
.pk-result {{ border-top: 1px solid var(--line); padding-top: var(--s-5); }}
.pk-result h3 {{ font-size: var(--fs-xl); }}
.pk-ver {{ font-weight: 700; color: var(--accent-ink); margin-top: var(--s-2); }}
.pf {{ display: grid; gap: var(--s-4); margin-top: var(--s-5); }}
.pf-row {{ display: grid; grid-template-columns: 90px 1fr; gap: var(--s-3); align-items: center; }}
.pf-row > span {{ font-weight: 700; font-size: var(--fs-sm); color: var(--ink-2); }}
.pf-row > span small {{ display: block; font-weight: 600; color: var(--muted); }}
.pf-note {{ margin-top: var(--s-3); padding: var(--s-3) var(--s-4); border-radius: 12px; background: var(--accent-tint); color: var(--ink); font-size: var(--fs-sm); }}
.pf-count {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: var(--s-3); margin-top: var(--s-4); font-weight: 700; }}
.pf-empty {{ text-align: center; padding: var(--s-7) 0; }}
@media (max-width: 600px) {{ .pf-row {{ grid-template-columns: 1fr; gap: var(--s-2); }} }}
""".replace("{{", "{").replace("}}", "}")

# CHANGED (29 Nov 2026, Taj: "what if they want to build muscle and strength, or build muscle and lose fat"):
# goals are multi-select. The tags are the app's own goals for each programme (lib/trainingLibrary.ts), plus
# glutes and sports and styles.
GOAL_CHIPS = [("all", "All"), ("muscle", "Build muscle"), ("strength", "Get stronger"), ("fatloss", "Lose fat"),
              ("fitness", "Get fitter"), ("glutes", "Glutes"), ("style", "Sports and styles")]
KIT_CHIPS = [("all", "Anywhere"), ("gym", "Gym"), ("dumbbells", "Dumbbells"), ("none", "No equipment"),
             ("bars", "Bar or rings"), ("kettlebells", "Kettlebells")]
DAY_CHIPS = [("all", "Any")] + [(str(d), str(d)) for d in range(2, 7)]


DL3 = ('<div class="dl3-wrap"><span class="dl3"><b>3</b>downloads per purchase</span>'
       '<span class="small muted">Save the zip the first time. Your copy has your email on every page, for your use only.</span></div>')


def card(i):
    k = i["key"]
    lo, hi = minutes_range(k)
    days = VERS[k]["days"]
    return f"""      <article class="card card--accent prog" id="{e(k)}" data-goal="{' '.join(i['tags'])}" data-kit="{KIT_ID[i['kit']]}" data-days="{' '.join(map(str, days))}">
        <p class="prog-tags"><span class="pill">{e(i['goal'])}</span><span class="pill pill--quiet">{e(i['kit'])}</span></p>
        <h3><a href="{page_url(i)}">{e(i['name'])}</a></h3>
        <p>{e(i['blurb'])}</p>
        <p class="card-meta">{days_text(days)} · {lo} to {hi} min a workout</p>
        <div class="card-foot prog-buy">
          <span><span class="prog-price">{e(PRICE)}</span><span class="prog-dl">3 downloads</span></span>
          <span class="prog-btns"><a class="btn btn--ghost btn--sm" href="{page_url(i)}">Learn more</a><a class="btn btn--training btn--sm" href="{e(i['link'])}" rel="noopener" aria-label="Buy {e(i['name'])} for {e(PRICE)}">Buy</a></span>
        </div>
      </article>"""


def chips(group, opts):
    return "".join(f'<button class="chip" type="button" data-f="{group}" data-v="{v}" aria-pressed="{"true" if v == "all" else "false"}">{e(t)}</button>' for v, t in opts)


def radio_chips(name, opts, checked):
    return "".join(f'<label class="chip"><input type="radio" name="{name}" value="{e(v)}"{" checked" if v == checked else ""}>{e(t)}</label>' for v, t in opts)


def picker_data():
    out = {}
    for i in ITEMS:
        k = i["key"]
        out[k] = {"n": i["name"], "b": i["blurb"], "l": i["link"], "d": VERS[k]["days"],
                  "v": {f"{v['d']}{v['l'][0]}": [v["w"], v["m"]] for v in VERS[k]["versions"]}}
    return json.dumps(out, separators=(",", ":"), ensure_ascii=False)


PICKER_JS = r"""
(function () {
  var P = __DATA__, PRICE = '__PRICE__';
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  // Filters. Goals are multi-select: a programme must have every goal picked. When none has them all,
  // the closest ones show (those with the most of them), with a note.
  var cards = [].slice.call(document.querySelectorAll('.prog'));
  var state = { goals: [], kit: 'all', days: 'all' };
  var count = document.getElementById('pfCount'), empty = document.getElementById('pfEmpty'), note = document.getElementById('pfNote');
  var NAMES = { muscle: 'muscle', strength: 'strength', fatloss: 'fat loss', fitness: 'fitness', glutes: 'glutes', style: 'a sport or style' };
  // Building muscle while losing fat: the efficient muscle programmes, and the fat loss ones that keep your muscle.
  var RECOMP = ['full-body', 'upper-lower', 'home-dumbbell', 'dumbbell-upper-lower', 'bodyweight-upper-lower', 'lean', 'dumbbell-burn', 'bodyweight-burn', 'kettlebell'];
  function list(a) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }
  function apply() {
    var g = state.goals;
    var base = cards.filter(function (c) {
      return (state.kit === 'all' || c.dataset.kit === state.kit) && (state.days === 'all' || c.dataset.days.split(' ').indexOf(state.days) > -1);
    });
    var recomp = g.indexOf('muscle') > -1 && g.indexOf('fatloss') > -1;
    var hits = function (c) {
      var t = c.dataset.goal.split(' ');
      if (recomp && RECOMP.indexOf(c.id) > -1) t = t.concat(['muscle', 'fatloss']);
      return g.filter(function (x) { return t.indexOf(x) > -1; }).length;
    };
    var shown = base.filter(function (c) { return hits(c) === g.length; });
    var closest = false;
    if (!shown.length && g.length > 1) {
      var best = Math.max.apply(null, base.map(hits).concat(0));
      if (best > 0) { shown = base.filter(function (c) { return hits(c) === best; }); closest = true; }
    }
    cards.forEach(function (c) { c.hidden = shown.indexOf(c) < 0; });
    var n = shown.length;
    count.textContent = closest ? n + ' closest ' + (n === 1 ? 'match' : 'matches')
      : n === cards.length ? 'All ' + n + ' programmes' : n + (n === 1 ? ' programme' : ' programmes');
    var msg = '';
    if (recomp && !closest) {
      msg = 'Losing fat comes mostly from eating in a small calorie deficit with plenty of protein, so train for muscle with any of these and let your food do the rest. <a href="/nutrition.html">Totality Nutrition</a> sets your numbers.';
    } else if (closest) {
      msg = 'No single programme covers ' + list(g.map(function (x) { return NAMES[x]; })) + ', so these are the closest.';
    }
    note.innerHTML = msg; note.hidden = !msg;
    empty.hidden = n > 0;
  }
  function press(f) {
    [].forEach.call(document.querySelectorAll('.chip[data-f="' + f + '"]'), function (b) {
      var on = f === 'goal' ? (b.dataset.v === 'all' ? !state.goals.length : state.goals.indexOf(b.dataset.v) > -1) : b.dataset.v === state[f];
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }
  function set(f, v) {
    if (f === 'goal') {
      if (v === 'all') state.goals = [];
      else { var i = state.goals.indexOf(v); if (i > -1) state.goals.splice(i, 1); else state.goals.push(v); }
    } else state[f] = v;
    press(f); apply();
  }
  [].forEach.call(document.querySelectorAll('.chip[data-f]'), function (b) { b.addEventListener('click', function () { set(b.dataset.f, b.dataset.v); }); });
  [].forEach.call(document.querySelectorAll('[data-clear]'), function (b) { b.addEventListener('click', function () { state.goals = []; state.kit = 'all'; state.days = 'all'; press('goal'); press('kit'); press('days'); apply(); }); });
  apply();

  // Help me pick. First choice, then the next best for the same answers.
  var REC = {
    muscle: {
      gym: function (d, l) { return d <= 2 ? ['full-body', 'upper-lower'] : d === 3 ? (l === 'B' ? ['full-body', 'new-school-bodybuilding'] : ['new-school-bodybuilding', 'full-body']) : d === 4 ? ['upper-lower', 'new-school-bodybuilding'] : d === 5 ? (l === 'B' ? ['upper-lower', 'push-pull-legs'] : ['push-pull-legs', 'body-part']) : ['push-pull-legs', 'new-school-bodybuilding']; },
      dumbbells: function (d) { return d <= 3 ? ['home-dumbbell', 'dumbbell-upper-lower'] : d === 4 ? ['dumbbell-upper-lower', 'dumbbell-ppl'] : ['dumbbell-ppl', 'dumbbell-upper-lower']; },
      none: function () { return ['bodyweight-upper-lower', 'calisthenics']; }
    },
    glutes: {
      gym: function (d) { return d <= 2 ? ['glutes-arms', 'lower-focus'] : ['lower-focus', 'glutes-arms']; },
      dumbbells: function () { return ['dumbbell-glutes', 'dumbbell-upper-lower']; },
      none: function () { return ['bodyweight-upper-lower', 'no-equipment']; }
    },
    strength: {
      gym: function (d, l) { return d <= 4 || l === 'B' ? ['strength', 'powerbuilding'] : ['powerlifting', 'powerbuilding']; },
      dumbbells: function () { return ['dumbbell-upper-lower', 'kettlebell']; },
      none: function () { return ['bodyweight-upper-lower', 'calisthenics']; }
    },
    // ADDED (29 Nov 2026): goals together.
    muscle_strength: {
      gym: function (d, l) { return d <= 3 ? ['full-body', 'upper-lower'] : d === 4 ? ['upper-lower', 'powerbuilding'] : l === 'B' ? ['upper-lower', 'powerbuilding'] : ['powerbuilding', 'upper-lower']; },
      dumbbells: function (d) { return d <= 3 ? ['home-dumbbell', 'dumbbell-upper-lower'] : ['dumbbell-upper-lower', 'home-dumbbell']; },
      none: function () { return ['bodyweight-upper-lower', 'calisthenics']; }
    },
    muscle_fatloss: {
      gym: function (d) { return d <= 3 ? ['full-body', 'lean'] : ['upper-lower', 'lean']; },
      dumbbells: function (d) { return d <= 3 ? ['home-dumbbell', 'dumbbell-burn'] : ['dumbbell-upper-lower', 'dumbbell-burn']; },
      none: function () { return ['bodyweight-upper-lower', 'bodyweight-burn']; }
    },
    fitness: {
      gym: function (d) { return d <= 4 ? ['lean', 'hybrid'] : ['hybrid', 'lean']; },
      dumbbells: function () { return ['dumbbell-burn', 'kettlebell']; },
      none: function () { return ['bodyweight-burn', 'no-equipment']; }
    }
  };
  var NOTE = {
    'glutes-none': 'Our glute programmes need dumbbells or a gym. With no kit, this one still trains your glutes and legs hard.',
    'strength-dumbbells': 'Heavy strength work needs a barbell. With dumbbells, this is the best fit.',
    'strength-none': 'With no equipment, this is the best fit. Got a pull-up bar? Look at Calisthenics too.'
  };
  var form = document.getElementById('pickForm');
  var out = document.getElementById('pkResult');
  var sportRow = document.getElementById('pkSport'), whereRow = document.getElementById('pkWhere');
  var LV = { B: 'Beginner', I: 'Intermediate', A: 'Advanced' };
  function closest(days, d) {
    var best = days[0];
    days.forEach(function (x) { if (x <= d) best = x; });
    return best;
  }
  function pick() {
    var goal = form.goal.value, where = form.where.value, d = parseInt(form.days.value, 10), l = form.level.value;
    var sport = goal === 'style';
    sportRow.hidden = !sport; whereRow.hidden = sport;
    var list = sport ? [form.sport.value] : REC[goal][where](d, l);
    var k = list[0], p = P[k], alt = list.slice(1).filter(function (x) { return x !== k; });
    var dd = closest(p.d, d), v = p.v[dd + l];
    var notes = [];
    if (NOTE[goal + '-' + where]) notes.push(NOTE[goal + '-' + where]);
    if (goal === 'muscle_strength' && where !== 'gym') notes.push('Heavy strength work needs a barbell, so this builds muscle and strength with what you have.');
    if (dd !== d) notes.push(p.n + ' goes up to ' + p.d[p.d.length - 1] + ' days a week, so we\'ve set you up on ' + dd + '. Use the extra day for a walk or some mobility work.');
    out.innerHTML = '<p class="kicker">Start with</p><h3>' + esc(p.n) + '</h3>' +
      '<p class="pk-ver">' + dd + ' days a week · ' + LV[l] + ' · ' + v[0] + ' weeks · about ' + v[1] + ' min a workout</p>' +
      '<p class="mt-3">' + esc(p.b) + '</p>' +
      notes.map(function (n) { return '<p class="small muted mt-3">' + esc(n) + '</p>'; }).join('') +
      (goal === 'muscle_fatloss' ? '<p class="small mt-3">Losing fat comes mostly from eating in a small calorie deficit with plenty of protein. Train for muscle with this, and <a href="/nutrition.html">Totality Nutrition</a> sets your numbers.</p>' : '') +
      '<p class="small mt-3">You get every version, so you can change your days or level later without paying again.</p>' +
      '<p class="mt-3"><span class="dl3"><b>3</b>downloads per purchase</span></p>' +
      '<div class="btn-row mt-4"><a class="btn btn--training" href="' + esc(p.l) + '" rel="noopener">Buy for ' + PRICE + '</a>' +
      '<a class="btn btn--ghost" href="/programmes/' + k + '.html">Learn more</a></div>' +
      (alt.length ? '<p class="small mt-4">Also worth a look: ' + alt.map(function (a) { return '<a href="/programmes/' + a + '.html">' + esc(P[a].n) + '</a>'; }).join(' or ') + '</p>' : '');
  }
  form.addEventListener('change', pick);
  form.addEventListener('submit', function (ev) { ev.preventDefault(); pick(); });
  pick();
})();
"""


def shop_page():
    cards = "\n".join(card(i) for i in ITEMS)
    styles = [i for i in ITEMS if "style" in i["tags"]]
    sport_opts = "".join(f'<option value="{i["key"]}">{e(i["name"])}</option>' for i in styles)
    faq = "\n".join(f"      <details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    schema = jsonld(
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Programmes", "item": URL}]},
        {"@context": "https://schema.org", "@type": "ItemList", "name": "Totality Training programmes", "numberOfItems": len(ITEMS),
         "itemListElement": [{"@type": "ListItem", "position": n + 1, "url": f"{SITE}{page_url(i)}", "name": i["name"]} for n, i in enumerate(ITEMS)]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    )
    js = PICKER_JS.replace("__DATA__", picker_data()).replace("__PRICE__", PRICE)
    return head(TITLE, DESC, URL, f"{SITE}/img/programmes/full-body-cover.webp", MAIN_CSS, schema) + f"""<section class="page-hero page-hero--tint">
  <div class="container pg-hero">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Programmes</nav>
      <p class="kicker">Training programmes</p>
      <h1>Know exactly what to lift, every session</h1>
      <p class="lead">{len(ITEMS)} programmes for muscle, strength, fat loss and sport. Buy one and you get every version of it, 2 to 6 days a week, Beginner to Advanced, as a PDF to follow and a spreadsheet to log your lifts. {e(PRICE)}, paid once.</p>
      {DL3}
      <ul class="pg-facts">
        <li>Gym, home or no equipment</li>
        <li>8 to 12 weeks</li>
        <li>Two swaps for every exercise</li>
      </ul>
      <div class="btn-row">
        <a class="btn btn--training btn--lg" href="#pick">Help me pick</a>
        <a class="btn btn--ghost" href="#shop">See every programme</a>
      </div>
    </div>
    <figure class="pg-shot">
      <img class="pg-back" src="/img/programmes/full-body-cover.webp" alt="Cover of the Full Body programme PDF: 3 days a week, Intermediate, 10 weeks" width="1287" height="909">
      <img class="pg-front" src="/img/programmes/full-body-week-1.webp" alt="Week 1 of the Full Body PDF, with sets, reps, rest, two swaps and a note for each exercise" width="1287" height="909">
    </figure>
  </div>
</section>

<section class="section" id="pick">
  <div class="container container--narrow">
    <div class="section-head">
      <h2>Help me pick</h2>
      <p class="section-sub">Four quick questions and we'll point you to the right programme and version.</p>
    </div>
    <form class="card pk" id="pickForm" novalidate>
      <fieldset>
        <legend>What's your main goal?</legend>
        <div class="chips">{radio_chips("goal", [("muscle", "Build muscle"), ("muscle_strength", "Muscle and strength"), ("muscle_fatloss", "Build muscle and lose fat"), ("strength", "Get stronger"), ("glutes", "Grow glutes and legs"), ("fitness", "Lose fat and get fitter"), ("style", "A sport or style")], "muscle")}</div>
      </fieldset>
      <fieldset id="pkWhere">
        <legend>Where do you train?</legend>
        <div class="chips">{radio_chips("where", [("gym", "A gym"), ("dumbbells", "Home, with dumbbells"), ("none", "No equipment")], "gym")}</div>
      </fieldset>
      <div id="pkSport" hidden>
        <label class="label" for="pkSportSel">Which one?</label>
        <select class="input" id="pkSportSel" name="sport">{sport_opts}</select>
      </div>
      <fieldset>
        <legend>How many days a week can you train?</legend>
        <div class="chips">{radio_chips("days", [(str(d), str(d)) for d in range(2, 7)], "3")}</div>
      </fieldset>
      <fieldset>
        <legend>How long have you been lifting?</legend>
        <div class="chips">{radio_chips("level", [("B", "New, or back after a break"), ("I", "6 months to 2 years"), ("A", "More than 2 years")], "B")}</div>
      </fieldset>
      <div class="pk-result" id="pkResult" aria-live="polite"><noscript><p>Turn on JavaScript to get a suggestion, or browse every programme below.</p></noscript></div>
    </form>
  </div>
</section>

<section class="section section--tint" id="shop">
  <div class="container">
    <div class="section-head">
      <h2>Every programme</h2>
      <p class="section-sub">{e(PRICE)} each, with every version from Beginner to Advanced. Tap Learn more to see how the week runs.</p>
      {DL3}
    </div>
    <div class="pf" role="group" aria-label="Filter programmes">
      <div class="pf-row"><span>Goal<small>Pick one or more</small></span><div class="chips">{chips("goal", GOAL_CHIPS)}</div></div>
      <div class="pf-row"><span>Where</span><div class="chips">{chips("kit", KIT_CHIPS)}</div></div>
      <div class="pf-row"><span>Days a week</span><div class="chips">{chips("days", DAY_CHIPS)}</div></div>
    </div>
    <div class="pf-count"><span id="pfCount" aria-live="polite">All {len(ITEMS)} programmes</span><button class="btn btn--ghost btn--sm" type="button" data-clear>Clear filters</button></div>
    <p class="pf-note" id="pfNote" hidden></p>
    <div class="grid-3 mt-5">
{cards}
    </div>
    <div class="pf-empty" id="pfEmpty" hidden>
      <p>Nothing matches all of those. Try another day count or where you train.</p>
      <div class="btn-row mt-4" style="justify-content:center"><button class="btn btn--training" type="button" data-clear>Clear filters</button></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <h2>What you get</h2>
      <p class="section-sub">One download, with everything you need to run the programme.</p>
    </div>
    <div class="grid-3">
      <article class="card"><h3>Every version</h3><p>2 to 6 days a week at Beginner, Intermediate and Advanced. Train 3 days now and 5 later, or move up a level, and you already have it.</p></article>
      <article class="card"><h3>A PDF to follow</h3><p>Every workout laid out week by week, with sets, reps, rest, how many reps to leave in the tank (RIR) and a coaching note for each exercise. Plus a glossary of every term.</p></article>
      <article class="card"><h3>A spreadsheet to log your lifts</h3><p>Write in your weights and reps as you go, and the Progress tab shows your best lift each week. Opens in Excel, Google Sheets and Numbers.</p></article>
      <article class="card"><h3>Blocks that keep you moving</h3><p>8 to 12 weeks in blocks. Most exercises change halfway so you don't go stale, your main lifts stay and get heavier, and the last week is lighter so you finish fresh.</p></article>
      <article class="card"><h3>The right amount of work</h3><p>Weekly sets for each muscle are set for your level, so beginners aren't buried and advanced lifters get enough to keep growing.</p></article>
      <article class="card"><h3>Two swaps for every exercise</h3><p>Machine taken, no cable stack or a sore shoulder? Every exercise has two swaps, so a busy gym never stops your session.</p></article>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <div class="section-head">
      <h2>See inside</h2>
      <p class="section-sub">Real pages from Full Body, 3 days a week at Intermediate.</p>
    </div>
    <div class="pg-peek">
      <figure><img src="/img/programmes/full-body-cover.webp" alt="The cover, with days a week, weeks, workout length and kit" width="1287" height="909" loading="lazy"><figcaption><b>The cover</b>Days a week, how many weeks, how long a workout takes and the kit you need.</figcaption></figure>
      <figure><img src="/img/programmes/full-body-plan.webp" alt="The plan page: your week, how the weeks run and how to progress" width="1287" height="909" loading="lazy"><figcaption><b>The plan</b>Your week, how the blocks run and exactly how to progress.</figcaption></figure>
      <figure><img src="/img/programmes/full-body-week-1.webp" alt="Week 1 with each exercise, sets, reps, rest, two swaps and a note" width="1287" height="909" loading="lazy"><figcaption><b>Every week</b>Each workout with sets, reps, rest, two swaps and a note on how to do it.</figcaption></figure>
    </div>
  </div>
</section>

<section class="section section--accent">
  <div class="container pg-app">
    <div>
      <h2>Rather train from your phone?</h2>
      <p class="section-sub">Every one of these programmes is in Totality Training, which fills in your weights and tells you when to go up. Strength Foundations and the Health Guidelines programmes are free, and the rest come with a Training plan.</p>
      <div class="btn-row mt-5">
        <a class="btn btn--training" href="/get-training.html">Get Totality Training</a>
        <a class="btn btn--ghost" href="/training.html#pricing">See Training plans</a>
      </div>
    </div>
    <img src="/img/app/tr_programme.webp" alt="A programme in the Totality Training app" width="585" height="1266" loading="lazy">
  </div>
</section>

<section class="section" id="faq">
  <div class="container container--narrow">
    <div class="section-head">
      <h2>Questions</h2>
    </div>
    <div class="faq">
{faq}
    </div>
    <p class="small muted mt-6">If you have an injury or a health condition, check with your doctor or physio before you start, and stop any exercise that causes sharp pain.</p>
  </div>
</section>
<script>{js}</script>
""" + FOOT


# ---------------------------------------------------------------------------------------------
# A Learn more page for each programme
# ---------------------------------------------------------------------------------------------

DETAIL_CSS = """
.pd-specs {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-3); margin: var(--s-5) 0 0; }}
.pd-specs div {{ background: #fff; border: 1.5px solid var(--line); border-radius: 12px; padding: 10px 12px; min-width: 0; }}
.pd-specs dt {{ font-size: var(--fs-xs); font-weight: 700; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }}
.pd-specs dd {{ margin: 2px 0 0; font-weight: 700; }}
.pd-buy {{ display: flex; flex-wrap: wrap; align-items: center; gap: var(--s-4); margin-top: var(--s-5); }}
.pd-buy .prog-price {{ font-size: 1.5rem; }}
.pd-fit {{ display: grid; grid-template-columns: 1.2fr 1fr; gap: var(--s-5); }}
.pd-fit > * {{ min-width: 0; }}
.pd-week {{ display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 8px; margin-top: var(--s-4); }}
.pd-day {{ border: 1.5px solid var(--line); border-radius: 12px; padding: 10px; background: #fff; min-width: 0; }}
.pd-day b {{ display: block; font-size: var(--fs-xs); text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); }}
.pd-day strong {{ display: block; margin-top: 4px; line-height: 1.25; overflow-wrap: anywhere; }}
.pd-day span {{ display: block; margin-top: 4px; font-size: var(--fs-xs); color: var(--ink-2); line-height: 1.35; }}
.pd-day.on {{ border-color: var(--accent); background: var(--accent-tint); }}
.pd-day.on b {{ color: var(--accent-ink); }}
.pd-blocks {{ display: flex; gap: 6px; margin-top: var(--s-4); }}
.pd-blocks div {{ background: var(--accent-tint); border-radius: 10px; padding: 8px 10px; min-width: 0; }}
.pd-blocks div.light {{ background: var(--surface); }}
.pd-blocks b {{ display: block; font-size: var(--fs-sm); }}
.pd-blocks span {{ font-size: var(--fs-xs); color: var(--ink-2); }}
.pd-sum {{ font-weight: 700; color: var(--accent-ink); }}
.pd-rir {{ overflow-x: auto; margin-top: var(--s-3); }}
.pd-rir table {{ border-collapse: collapse; min-width: 100%; font-size: var(--fs-sm); }}
.pd-rir th, .pd-rir td {{ border: 1px solid var(--line); padding: 6px 8px; text-align: center; white-space: nowrap; }}
.pd-rir th {{ background: var(--surface); font-size: var(--fs-xs); }}
.pd-rir th:first-child, .pd-rir td:first-child {{ text-align: left; }}
.pd-rir td.hard {{ color: var(--accent-ink); font-weight: 800; }}
.pd-rir td.light, .pd-rir th.light {{ background: var(--accent-tint); }}
.pd-controls {{ display: grid; gap: var(--s-4); }}
.pd-controls fieldset {{ border: 0; padding: 0; margin: 0; min-width: 0; }}
.pd-controls > * {{ min-width: 0; }}
.pd-controls .chips {{ margin-top: var(--s-2); }}
@media (max-width: 860px) {{ .pd-fit {{ grid-template-columns: 1fr; }} .pd-week {{ grid-template-columns: 1fr; }} .pd-day:not(.on) {{ display: none; }} .pd-specs {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} .pd-blocks {{ flex-direction: column; }} }}
""".replace("{{", "{").replace("}}", "}")


def week_html(v):
    days = DAY_LAYOUT.get(len(v["s"]), DAY_LAYOUT[7])
    by_day = dict(zip(days, v["s"]))
    out = []
    for d in range(1, 8):
        s = by_day.get(d)
        if s:
            out.append(f'<div class="pd-day on"><b>{WEEKDAY[d - 1]}</b><strong>{e(s[0])}</strong><span>{e(s[1])}</span></div>')
        else:
            out.append(f'<div class="pd-day"><b>{WEEKDAY[d - 1]}</b><span>Rest</span></div>')
    return "".join(out)


def blocks_html(v):
    total = v["w"]
    bs = v["b"]
    out = []
    for n, (frm, label) in enumerate(bs):
        to = (bs[n + 1][0] - 1) if n + 1 < len(bs) else total - 1
        if to < frm:
            continue
        name = label or ("First half" if frm == 1 else "Second half")
        out.append(f'<div style="flex:{to - frm + 1}"><b>{e(name)}</b><span>{"Week " + str(frm) if frm == to else f"Weeks {frm} to {to}"}</span></div>')
    out.append(f'<div class="light" style="flex:1"><b>Lighter week</b><span>Week {total}</span></div>')
    return "".join(out)


RIR_LABEL = {"heavy": "Heavy main lifts", "lift": "Other lifts", "isolation": "Isolation work", "core": "Core work"}


def rir_html(v):
    if not v.get("k") or not v.get("r"):
        return '<p class="small muted">This version is all bodyweight sets to failure, timed holds and skill work, so there are no RIR targets.</p>'
    w = v["w"]
    head = "".join(f'<th class="{"light" if i == w else ""}">Wk {i}</th>' for i in range(1, w + 1))
    rows = ""
    for j, k in enumerate(v["k"]):
        vals = [r[j] for r in v["r"]]
        low = min(x for x in vals[:-1] if x is not None)
        rows += f'<tr><td>{RIR_LABEL[k]}</td>' + "".join(
            f'<td class="{"light" if i == w else ("hard" if x == low else "")}">{"" if x is None else x}</td>' for i, x in enumerate(vals, 1)) + "</tr>"
    return f'<table><thead><tr><th>RIR</th>{head}</tr></thead><tbody>{rows}</tbody></table>'


def cap(s):
    return s[0].upper() + s[1:] if s else s


DETAIL_JS = r"""
(function () {
  var V = __VERS__, PROG = __PROGS__;
  var LAYOUT = {1: [1], 2: [1, 4], 3: [1, 3, 5], 4: [1, 2, 4, 5], 5: [1, 2, 3, 5, 6], 6: [1, 2, 3, 4, 5, 6], 7: [1, 2, 3, 4, 5, 6, 7]};
  var WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var form = document.getElementById('pdForm');
  function show() {
    var d = parseInt(form.days.value, 10), l = form.level.value;
    var v = V.filter(function (x) { return x.d === d && x.l === l; })[0];
    if (!v) return;
    document.getElementById('pdSum').textContent = d + ' days a week · ' + l + ' · ' + v.w + ' weeks · about ' + v.m + ' min a workout';
    var days = LAYOUT[v.s.length] || LAYOUT[7], by = {};
    days.forEach(function (x, i) { by[x] = v.s[i]; });
    var w = '';
    for (var i = 1; i <= 7; i++) {
      var s = by[i];
      w += s ? '<div class="pd-day on"><b>' + WD[i - 1] + '</b><strong>' + esc(s[0]) + '</strong><span>' + esc(s[1]) + '</span></div>'
             : '<div class="pd-day"><b>' + WD[i - 1] + '</b><span>Rest</span></div>';
    }
    document.getElementById('pdWeek').innerHTML = w;
    var b = '', bs = v.b;
    bs.forEach(function (x, n) {
      var to = n + 1 < bs.length ? bs[n + 1][0] - 1 : v.w - 1;
      if (to < x[0]) return;
      var name = x[1] || (x[0] === 1 ? 'First half' : 'Second half');
      b += '<div style="flex:' + (to - x[0] + 1) + '"><b>' + esc(name) + '</b><span>' + (x[0] === to ? 'Week ' + to : 'Weeks ' + x[0] + ' to ' + to) + '</span></div>';
    });
    b += '<div class="light" style="flex:1"><b>Lighter week</b><span>Week ' + v.w + '</span></div>';
    document.getElementById('pdBlocks').innerHTML = b;
    var p = PROG[v.p];
    document.getElementById('pdProg').textContent = p.charAt(0).toUpperCase() + p.slice(1);
    var LBL = { heavy: 'Heavy main lifts', lift: 'Other lifts', isolation: 'Isolation work', core: 'Core work' };
    var t = '';
    if (v.k && v.k.length && v.r && v.r.length) {
      var head = '';
      for (var wk = 1; wk <= v.w; wk++) head += '<th class="' + (wk === v.w ? 'light' : '') + '">Wk ' + wk + '</th>';
      var rows = '';
      v.k.forEach(function (k, j) {
        var vals = v.r.map(function (r) { return r[j]; });
        var low = Math.min.apply(null, vals.slice(0, -1).filter(function (x) { return x != null; }));
        rows += '<tr><td>' + LBL[k] + '</td>' + vals.map(function (x, i) {
          return '<td class="' + (i + 1 === v.w ? 'light' : (x === low ? 'hard' : '')) + '">' + (x == null ? '' : x) + '</td>';
        }).join('') + '</tr>';
      });
      t = '<table><thead><tr><th>RIR</th>' + head + '</tr></thead><tbody>' + rows + '</tbody></table>';
    } else {
      t = '<p class="small muted">This version is all bodyweight sets to failure, timed holds and skill work, so there are no RIR targets.</p>';
    }
    document.getElementById('pdRir').innerHTML = t;
    document.getElementById('pdFail').hidden = !v.f;
  }
  form.addEventListener('change', show);
})();
"""


def related(i):
    keys = [i["alt"]["key"]] + [x["key"] for x in ITEMS if x["group"] == i["group"] and x["key"] not in (i["key"], i["alt"]["key"])]
    return [BY_KEY[k] for k in keys[:3]]


def detail_page(i):
    k = i["key"]
    V = VERS[k]
    days = V["days"]
    sample = next(v for v in V["versions"] if v["d"] == V["sample"] and v["l"] == "Intermediate")
    lo, hi = minutes_range(k)
    url = f"{SITE}{page_url(i)}"
    title = f"{i['name']} programme: PDF and spreadsheet"
    desc = f"{i['blurb']} {days_text(days)}, Beginner to Advanced. {PRICE}, paid once."
    specs = [("Goal", i["goal"]), ("Days a week", days_text(days).replace(" days a week", "")), ("Level", "Beginner to Advanced"),
             ("Length", weeks_text(k)), ("Workouts", f"{lo} to {hi} min"), ("Kit", i["kit"])]
    alt = BY_KEY[i["alt"]["key"]]
    rel = "\n".join(card(r) for r in related(i))
    vers = json.dumps([{"d": v["d"], "l": v["l"], "w": v["w"], "m": v["m"], "b": v["b"], "p": v["p"], "s": v["s"], "k": v.get("k", []), "r": v.get("r", []), "f": v.get("f", False)} for v in V["versions"]],
                      separators=(",", ":"), ensure_ascii=False)
    js = DETAIL_JS.replace("__VERS__", vers).replace("__PROGS__", json.dumps(V["progressions"], ensure_ascii=False))
    img = f"/img/programmes/{k}"
    schema = jsonld(
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Programmes", "item": URL},
            {"@type": "ListItem", "position": 3, "name": i["name"], "item": url}]},
        {"@context": "https://schema.org", "@type": "Product", "name": f"{i['name']} programme (PDF and spreadsheet)",
         "description": i["lead"], "brand": {"@type": "Brand", "name": "Totality Training"},
         "image": f"{SITE}{img}-cover.webp",
         "offers": {"@type": "Offer", "price": AMOUNT, "priceCurrency": "AUD", "availability": "https://schema.org/InStock", "url": url}},
    )
    day_chips = radio_chips("days", [(str(d), str(d)) for d in days], str(sample["d"]))
    lvl_chips = radio_chips("level", [(l, l) for l in LEVELS], "Intermediate")
    return head(title, desc, url, f"{SITE}{img}-cover.webp", DETAIL_CSS, schema) + f"""<section class="page-hero page-hero--tint">
  <div class="container pg-hero">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/programmes.html">Programmes</a> / {e(i['name'])}</nav>
      <p class="kicker">{e(i['goal'])}</p>
      <h1>{e(i['name'])}</h1>
      <p class="lead">{e(i['lead'])}</p>
      <dl class="pd-specs">
        {''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in specs)}
      </dl>
      <div class="pd-buy">
        <span class="prog-price">{e(PRICE)}</span>
        <a class="btn btn--training btn--lg" href="{e(i['link'])}" rel="noopener">Buy {e(i['name'])}</a>
      </div>
      <p class="small muted mt-3">Every version included. Pay once, download straight away.</p>
      {DL3}
    </div>
    <figure class="pg-shot">
      <img class="pg-back" src="{img}-cover.webp" alt="Cover of the {e(i['name'])} PDF" width="1287" height="909">
      <img class="pg-front" src="{img}-plan.webp" alt="The plan page of the {e(i['name'])} PDF: the week, the blocks and how to progress" width="1287" height="909">
    </figure>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="pd-fit">
      <div class="card">
        <h2 class="h3">This is for you if</h2>
        <ul class="ticks mt-4">
          {''.join(f'<li>{e(t)}</li>' for t in i['for'])}
        </ul>
      </div>
      <div class="card">
        <h2 class="h3">Not quite right?</h2>
        <p class="mt-3">{e(i['alt']['text'])}</p>
        <div class="btn-row mt-4"><a class="btn btn--ghost" href="{page_url(alt)}">See {e(alt['name'])}</a><a class="btn btn--ghost" href="/programmes.html#pick">Help me pick</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" id="week">
  <div class="container">
    <div class="section-head">
      <h2>How your week runs</h2>
      <p class="section-sub">Pick your days and level to see the week, the blocks and how you progress.</p>
    </div>
    <form class="card pd-controls" id="pdForm" onsubmit="return false">
      <fieldset><legend class="label">Days a week</legend><div class="chips">{day_chips}</div></fieldset>
      <fieldset><legend class="label">Level</legend><div class="chips">{lvl_chips}</div></fieldset>
      <div>
        <p class="pd-sum" id="pdSum" aria-live="polite">{sample['d']} days a week · Intermediate · {sample['w']} weeks · about {sample['m']} min a workout</p>
        <div class="pd-week" id="pdWeek">{week_html(sample)}</div>
        <h3 class="mt-5">The blocks</h3>
        <div class="pd-blocks" id="pdBlocks">{blocks_html(sample)}</div>
        <p class="small muted mt-3">Most exercises change for a close variation in the second half. Your staple lifts stay and get heavier.</p>
        <h3 class="mt-5">How you progress</h3>
        <p class="mt-2" id="pdProg">{e(cap(V['progressions'][sample['p']]))}</p>
        <h3 class="mt-5">How hard you push</h3>
        <p class="mt-2">RIR is reps in reserve: the good reps to leave in the tank on each set. Each block starts easier and gets harder, and the hardest week is in red. Every exercise in the PDF shows its own RIR.</p>
        <div class="pd-rir" id="pdRir">{rir_html(sample)}</div>
        <p class="small muted mt-3" id="pdFail"{'' if sample.get('f') else ' hidden'}>Bodyweight sets marked Failure go to failure every week.</p>
      </div>
    </form>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <h2>See inside</h2>
      <p class="section-sub">Real pages from {e(i['name'])}, {V['sample']} days a week at Intermediate.</p>
    </div>
    <div class="pg-peek">
      <figure><img src="{img}-cover.webp" alt="The cover of {e(i['name'])}" width="1287" height="909" loading="lazy"><figcaption><b>The cover</b>Days a week, weeks, workout length and kit.</figcaption></figure>
      <figure><img src="{img}-plan.webp" alt="The plan page of {e(i['name'])}" width="1287" height="909" loading="lazy"><figcaption><b>The plan</b>Your week, the blocks and how to progress.</figcaption></figure>
      <figure><img src="{img}-week-1.webp" alt="Week 1 of {e(i['name'])}" width="1287" height="909" loading="lazy"><figcaption><b>Week 1</b>Every exercise with sets, reps, rest, two swaps and a coaching note.</figcaption></figure>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="container">
    <div class="section-head">
      <h2>What's in the download</h2>
    </div>
    <div class="grid-3">
      <article class="card"><h3>Every version</h3><p>{days_text(days).capitalize()} at Beginner, Intermediate and Advanced. Change your days or move up a level whenever you like.</p></article>
      <article class="card"><h3>A PDF for each version</h3><p>Every week laid out with sets, reps, rest, RIR, two swaps and a coaching note for each exercise, plus how hard to push each week and a glossary of every term.</p></article>
      <article class="card"><h3>A spreadsheet for each version</h3><p>Log your weights and reps, pick your swaps from a drop down, and watch your best lifts climb on the Progress tab.</p></article>
    </div>
  </div>
</section>

<section class="section section--accent">
  <div class="container pg-app">
    <div>
      <h2>Start {e(i['name'])} today</h2>
      <p class="section-sub">{e(PRICE)}, paid once. You come straight back to your download, and we email you a link too.</p>
      {DL3}
      <div class="btn-row mt-5">
        <a class="btn btn--training btn--lg" href="{e(i['link'])}" rel="noopener">Buy {e(i['name'])}</a>
        <a class="btn btn--ghost" href="/get-training.html">Or follow it in the app</a>
      </div>
    </div>
    <img src="/img/app/tr_programme.webp" alt="A programme in the Totality Training app" width="585" height="1266" loading="lazy">
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <h2>More programmes</h2>
    </div>
    <div class="grid-3">
{rel}
    </div>
    <p class="mt-5"><a href="/programmes.html#shop">See all {len(ITEMS)} programmes</a> · <a href="/programmes.html#faq">Questions</a></p>
    <p class="small muted mt-4">If you have an injury or a health condition, check with your doctor or physio before you start, and stop any exercise that causes sharp pain.</p>
  </div>
</section>
<script>{js}</script>
""" + FOOT


if __name__ == "__main__":
    (ROOT / "programmes.html").write_text(shop_page(), encoding="utf-8")
    (ROOT / "programmes").mkdir(exist_ok=True)
    for i in ITEMS:
        (ROOT / "programmes" / f"{i['key']}.html").write_text(detail_page(i), encoding="utf-8")
    print(f"wrote programmes.html and {len(ITEMS)} Learn more pages")
