#!/usr/bin/env python3
"""Savings sections on the comparison pages (1 Dec 2026, Taj: actual prices in AUD, and plainly how much
people save switching plus the extras they get).

    python3 tools/build_compare_savings.py

Reads data/compare-savings.json (competitor figures, exchange rate) and data/plans.json (Totality prices).
For each compare/<slug>.html it:
  - writes a "What you save" section straight after the page hero, between <!-- savings:start --> and
    <!-- savings:end --> (replaced on every run),
  - adds the Australian dollar amount after each US dollar price in the competitor's table cells,
  - and on compare/index.html adds the AUD amounts to the prices table and a "Save up to" line on each card.
Run it after tools/build_compare_more.py, which rewrites the Nutrition comparison pages.
Rows where the competitor costs less stay in and say so: never overstate a saving.
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLANS = json.loads((ROOT / 'data/plans.json').read_text(encoding='utf-8'))
DATA = json.loads((ROOT / 'data/compare-savings.json').read_text(encoding='utf-8'))
MORE = json.loads((ROOT / 'data/compare-more.json').read_text(encoding='utf-8'))
AUD_PER_USD = 1 / DATA['rate']['usd_per_aud']


def money(x):
    return f"A${x:,.2f}"


def usd(x):
    return f"{int(x):,}" if x == int(x) else f"{x:,.2f}"


def price(v):
    return float(str(v).replace('A$', '').replace(',', ''))


TIERS = {t['id']: t for t in PLANS['tiers']}
ADDONS = {a['id']: a for a in PLANS['addons']}
NUTRI = {p['id']: p for p in PLANS['nutrition']['plans']}
NAMES = {'pos': 'POS add-on', 'store_app_solo': 'store app add-on', 'store_app_gym': 'store app add-on',
         'nutrition': 'Totality Nutrition', 'nutrition_ai': 'Totality Nutrition + AI'}


def ours(ids, period):
    total, names = 0.0, []
    for i in ids:
        if i in TIERS:
            total += price(TIERS[i]['yearly'] if period == 'year' else TIERS[i]['monthly'])
            names.append(TIERS[i]['name'])
        elif i in NUTRI:
            total += price(NUTRI[i]['yearly'] if period == 'year' else NUTRI[i]['monthly'])
            names.append(NAMES[i])
        else:
            total += price(ADDONS[i]['price'])
            names.append(NAMES.get(i, ADDONS[i]['name']))
    return round(total, 2), ' plus '.join(names)


def rows_for(slug, key='rows'):
    page = DATA['pages'][slug]
    out = []
    for r in page.get(key, []):
        period = r.get('period', 'month')
        if r.get('parts'):  # a coaching app plus gym software, each in its own currency
            r = dict(r, them=round(sum(a * (AUD_PER_USD if c == 'USD' else 1) for _, a, c in r['parts']), 2))
            them_aud = r['them']
        else:
            them_aud = round(r['them'] * AUD_PER_USD, 2) if page['currency'] == 'USD' else r['them']
        our_price, our_desc = ours(r['ours'], period)
        diff = round(them_aud - our_price, 2)
        yearly = diff if period == 'year' else round(diff * 12, 2)
        out.append(dict(r, period=period, them_aud=them_aud, ours_price=our_price,
                        ours_desc=r.get('ours_desc', our_desc), diff=diff, yearly=yearly,
                        addon=key == 'addons'))
    return out


def them_cell(page, r):
    per = 'a year' if r['period'] == 'year' else 'a month'
    if r.get('parts'):
        bits = ' plus '.join(f"{n} {'US$' if c == 'USD' else 'A$'}{usd(a)}" for n, a, c in r['parts'])
        return f"<strong>{money(r['them_aud'])}</strong> {per}<br><span class=\"small muted\">{html.escape(bits)}</span>"
    if r['them'] == 0:
        return f"<strong>Included</strong><br><span class=\"small muted\">{html.escape(r['them_desc'])}</span>"
    if page['currency'] == 'USD':
        sign = '$' if page.get('currency_note') else 'US$'
        main = f"{sign}{usd(r['them'])} {per} <strong>({money(r['them_aud'])})</strong>"
    else:
        main = f"<strong>{money(r['them_aud'])}</strong> {per}"
    return f"{main}<br><span class=\"small muted\">{html.escape(r['them_desc'])}</span>"


def save_cell(page, r):
    per = 'a year' if r['period'] == 'year' else 'a month'
    if r['diff'] > 0:
        extra = '' if r['period'] == 'year' else f"<br><span class=\"small muted\">{money(r['yearly'])} a year</span>"
        return f"<strong class=\"save\">{money(r['diff'])} {per}</strong>{extra}"
    if r['diff'] < 0 and r['them'] == 0:
        return f"Included with {html.escape(page['name'])}"
    if r['diff'] < 0:
        return f"{html.escape(page['name'])} costs {money(-r['diff'])} {per} less"
    return 'Same price'


def summary(page, rows):
    name = page['name']
    if page.get('summary'):
        slug = next(k for k, v in DATA['pages'].items() if v is page)
        by = {r['label']: r for r in rows + rows_for(slug, 'addons') + rows_for(slug, 'gym_rows') + rows_for(slug, 'stack_rows')}
        return re.sub(r'\{([ym]):([^}]+)\}',
                      lambda m: money(abs(by[m.group(2)]['yearly' if m.group(1) == 'y' else 'diff'])), page['summary'])
    best = max((r for r in rows if r['diff'] > 0), key=lambda r: r['yearly'], default=None)
    cheaper = [r['label'][0].lower() + r['label'][1:] for r in rows if r['diff'] < 0]
    parts = []
    if best:
        what = best['label'][0].lower() + best['label'][1:]
        parts.append(f"Switching from {name} saves you up to <strong>{money(best['yearly'])} a year</strong> ({html.escape(what)}).")
    if cheaper:
        parts.append(f"{html.escape(name)} costs less for {html.escape(', '.join(cheaper[:-1]) + (' and ' if len(cheaper) > 1 else '') + cheaper[-1])}.")
    return ' '.join(parts)


def headline(slug):
    rows = rows_for(slug)
    best = max((r for r in rows if r['diff'] > 0), key=lambda r: r['yearly'], default=None)
    if not best:  # gym software pages: the saving is running coaching and the gym in one app
        best = max((r for r in rows_for(slug, 'stack_rows') if r['diff'] > 0), key=lambda r: r['yearly'], default=None)
    return best['yearly'] if best else None


def extras(slug, page):
    if page.get('nutrition'):
        for n in MORE['nutrition']:
            if n['slug'] == slug:
                items = [re.sub(r'^You want (to )?', '', x) for x in n['us_better']]
                return [x[0].upper() + x[1:] for x in items]
    return page['extras']


def section(slug):
    page = DATA['pages'][slug]
    rows = rows_for(slug)
    nut = page.get('nutrition')
    ours_name = 'Totality Nutrition' if nut else 'Totality'
    out = ['<!-- savings:start -->', '<section class="section section--tint">', '  <div class="container">',
           f"    <h2>{html.escape(page.get('heading') or (('What you save switching from ' if rows else 'Switching from ') + page['name']))}</h2>"]
    s = summary(page, rows)
    if s:
        out.append(f'    <p class="lead">{s}</p>')
    if rows:
        out += table(page, rows, ours_name, 'Monthly cost of')
    note = page['basis']
    if page['currency'] == 'USD':
        note += (f" {html.escape(page.get('currency_note', ''))} US dollars converted at the Reserve Bank of Australia rate on "
                 f"{DATA['rate']['date']} (US$1 = A${AUD_PER_USD:.4f}).").replace('  ', ' ')
    note += f" Prices checked {DATA['checked']}."
    out.append(f'    <p class="small muted mt-4">{note}</p>')
    gyms = rows_for(slug, 'gym_rows')
    if gyms:
        out.append('    <h3 class="mt-5">Gyms and studios</h3>')
        out += table(page, gyms, ours_name, 'Gym plan prices of')
        out.append(f'    <p class="small muted mt-4">{html.escape(page.get("gym_note", ""))}</p>')
    stacks = rows_for(slug, 'stack_rows')
    if stacks:
        out.append('    <h3 class="mt-5">Running a gym on a coaching app plus gym software</h3>')
        out += table(page, stacks, ours_name, 'Coaching app plus gym software against')
        out.append(f'    <p class="small muted mt-4">{html.escape(page.get("stack_note", ""))} US dollars converted at the Reserve Bank of Australia rate on {DATA["rate"]["date"]}.</p>')
    adds = rows_for(slug, 'addons')
    if adds:
        out.append('    <h3 class="mt-5">Add-ons compared</h3>')
        out += table(page, adds, ours_name, 'Add-on prices of')
    ex = extras(slug, page)
    if ex:
        out += [f'    <h3 class="mt-5">{"What you get with" if nut else "Included with"} {ours_name}</h3>', '    <ul class="ticks ticks--orange">']
        out += [f'      <li>{html.escape(x)}</li>' for x in ex]
        out.append('    </ul>')
    out += ['  </div>', '</section>', '<!-- savings:end -->']
    return '\n'.join(out)


def table(page, rows, ours_name, cap):
    out = ['    <div class="table-wrap mt-4">', '      <table class="table cmp-table save-table">',
           f'        <caption class="visually-hidden">{cap} {html.escape(page["name"])} and {ours_name} in Australian dollars</caption>',
           f'        <thead><tr><th scope="col">&nbsp;</th><th scope="col">{html.escape(page["name"])}</th><th scope="col">{ours_name}</th><th scope="col">You save</th></tr></thead>',
           '        <tbody>']
    for r in rows:
        per = 'a year' if r['period'] == 'year' else 'a month'
        them, us = html.escape(page['name'], quote=True), html.escape(ours_name, quote=True)
        out.append(f"          <tr><th scope=\"row\">{html.escape(r['label'])}</th><td data-label=\"{them}\">{them_cell(page, r)}</td>"
                   f"<td data-label=\"{us}\"><strong>{money(r['ours_price'])}</strong> {per}<br><span class=\"small muted\">{html.escape(r['ours_desc'])}</span></td>"
                   f"<td data-label=\"You save\">{save_cell(page, r)}</td></tr>")
    out += ['        </tbody>', '      </table>', '    </div>']
    return out


# The lookahead stops a shorter number matching inside an already converted one ("US$19.90 (A$...").
NUM = r'(\d(?:[\d,]*\d)?(?:\.\d+)?)(?!\d|[.,]\d| \(A\$)'
USD_RE = re.compile(r'US\$' + NUM)
BARE_RE = re.compile(r'(?<![A-Z$])\$' + NUM)


def aud_after(text, bare=False):
    def rep(m):
        return f"{m.group(0)} ({money(float(m.group(1).replace(',', '')) * AUD_PER_USD)})"
    text = USD_RE.sub(rep, text)
    return BARE_RE.sub(rep, text) if bare else text


def convert_first_cells(body, bare):
    # Only the competitor column: the first <td> after each row heading.
    return re.sub(r'(<th scope="row">[^<]*</th><td>)(.*?)(</td>)',
                  lambda m: m.group(1) + aud_after(m.group(2), bare) + m.group(3), body)


def page(slug):
    p = ROOT / 'compare' / f'{slug}.html'
    s = p.read_text(encoding='utf-8')
    info = DATA['pages'][slug]
    s = re.sub(r'\n*<!-- savings:start -->.*?<!-- savings:end -->\n*', '\n\n', s, flags=re.S)
    hero_end = s.index('</section>', s.index('<section class="page-hero">')) + len('</section>')
    s = s[:hero_end] + '\n\n' + section(slug) + '\n\n' + s[hero_end:].lstrip('\n')
    if info['currency'] == 'USD':
        start = s.index('<!-- savings:end -->')
        s = s[:start] + convert_first_cells(s[start:], bool(info.get('currency_note')))
    p.write_text(s, encoding='utf-8')


def index():
    p = ROOT / 'compare' / 'index.html'
    s = p.read_text(encoding='utf-8')
    for slug, info in DATA['pages'].items():
        link = f'href="/compare/{slug}.html"'
        if link not in s:
            continue
        i = s.index(link)
        card_end = s.index('</a>', i)
        card = s[i:card_end]
        card = re.sub(r'<!-- save -->.*?<!-- /save -->', '', card)
        y = headline(slug)
        if y:
            line = f'<!-- save --><p class="save"><strong>Save up to {money(y)} a year</strong> by switching</p><!-- /save -->'
            card = card.replace('<p class="card-foot', line + '<p class="card-foot', 1)
        s = s[:i] + card + s[card_end:]
        # Prices table row for this app.
        if info['currency'] == 'USD':
            m = re.search(r'(<tr><th scope="row"><a[^>]*' + re.escape(link) + r'[^>]*>.*?</tr>)', s)
            if m:
                bare = bool(info.get('currency_note'))
                row = re.sub(r'(<td>)(.*?)(</td>)', lambda k: k.group(1) + aud_after(k.group(2), bare) + k.group(3), m.group(1))
                s = s[:m.start()] + row + s[m.end():]
    p.write_text(s, encoding='utf-8')


if __name__ == '__main__':
    for slug in DATA['pages']:
        page(slug)
        print(slug, headline(slug))
    index()
