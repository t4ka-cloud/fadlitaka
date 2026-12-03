"""Build the static portfolio pages in English (/) and Indonesian (/id/).

Run from the repo root:  python3 tools/build_pages.py
Content lives in tools/content.py. Output is plain HTML committed to the repo,
so GitHub Pages serves it with no build step.
All links are relative because the site lives at a sub-path (/fadlitaka/).
"""
import html
from pathlib import Path

from content import SITE, PAGES, T, CASES, SUPPORTING, DEMOS, CERTS, FAQ, STEPS

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("en", "id")
NAV = [("case-studies/", "nav_cases"), ("projects/", "nav_projects"), ("services/", "nav_services"), ("about/", "nav_about"), ("contact/", "nav_contact")]


def e(s):
    return html.escape(s, quote=True)


def t(key, lang):
    return T[key][lang]


def pick(v, lang):
    return v[lang] if isinstance(v, dict) else v


def out_path(path, lang):
    """path like '' or 'about/' -> file on disk."""
    base = ROOT if lang == "en" else ROOT / "id"
    return base / path / "index.html"


def rel_root(path, lang):
    depth = path.count("/") + (1 if lang == "id" else 0)
    return "../" * depth if depth else "./"


def href(target, path, lang, target_lang=None):
    """Relative link from page (path, lang) to target page in target_lang."""
    target_lang = target_lang or lang
    prefix = rel_root(path, lang)
    return prefix + ("" if target_lang == "en" else "id/") + target


def wa_link(lang, text=None):
    msg = text or t("wa_prefill", lang)
    from urllib.parse import quote
    return "https://wa.me/%s?text=%s" % (SITE["wa_number"], quote(msg))


def head(title, desc, path, lang):
    r = rel_root(path, lang)
    canon = SITE["base_url"] + ("" if lang == "en" else "id/") + path
    alt_en = SITE["base_url"] + path
    alt_id = SITE["base_url"] + "id/" + path
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="id" href="{alt_id}">
<link rel="alternate" hreflang="x-default" href="{alt_en}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#F7F6F3">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/plus-jakarta-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/plus-jakarta-sans-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/tokens.css">
<link rel="stylesheet" href="{r}assets/css/base.css">
<link rel="stylesheet" href="{r}assets/css/components.css">
<link rel="stylesheet" href="{r}assets/css/site.css">
</head>
<body>
<a class="skip-link" href="#main">{t('skip', lang)}</a>
"""


def header(path, lang, active):
    r = rel_root(path, lang)
    links = []
    for target, key in NAV:
        cur = ' aria-current="page"' if active == target else ""
        links.append(f'<a href="{href(target, path, lang)}"{cur}>{t(key, lang)}</a>')
    other = "id" if lang == "en" else "en"
    switch = (
        f'<span class="lang" aria-label="{t("lang_label", lang)}">'
        + (f'<span aria-current="true">EN</span><a href="{href(path, path, lang, "id")}" hreflang="id" lang="id">ID</a>' if lang == "en"
           else f'<a href="{href(path, path, lang, "en")}" hreflang="en" lang="en">EN</a><span aria-current="true">ID</span>')
        + "</span>"
    )
    return f"""<header class="site-header">
  <div class="container site-header__inner">
    <a class="brand" href="{href('', path, lang)}"><img class="brand__photo" src="{r}{SITE['photo']}" alt="" width="32" height="32">Fadli Taka</a>
    <span class="availability header-availability">{t('availability', lang)}</span>
    <nav class="nav" id="site-nav" aria-label="{t('nav_label', lang)}">{''.join(links)}</nav>
    <div class="header-tools">{switch}<button class="btn btn--sm nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">{t('menu', lang)}</button></div>
  </div>
</header>
<main id="main">
"""


def footer(path, lang):
    r = rel_root(path, lang)
    return f"""</main>
<footer class="site-footer">
  <div class="container site-footer__grid">
    <div>
      <p class="site-footer__name">Fadli Taka</p>
      <p class="text-2">{t('tagline', lang)}</p>
    </div>
    <ul class="site-footer__links">
      <li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li>
      <li><a href="{wa_link(lang)}" rel="noopener">WhatsApp {SITE['wa_display']}</a></li>
      <li><a href="{SITE['github']}" rel="noopener">GitHub</a></li>
    </ul>
    <p class="text-3 site-footer__copy">&copy; 2026 Alim Fadli Prakoso (Fadli Taka)</p>
  </div>
</footer>
<script src="{r}assets/js/site.js"></script>
</body>
</html>
"""


def label(num, text):
    return f'<p class="label"><span class="label__num">{num}</span> / {e(text)}</p>'


def case_card(c, path, lang, num):
    return f"""<a class="card card--link case-card reveal" href="{href('case-studies/' + c['slug'] + '/', path, lang)}">
  <p class="label" style="margin:0"><span class="label__num">{num:02d}</span> / {e(pick(c['sector'], lang))}</p>
  <h3 class="card__title">{e(pick(c['title'], lang))}</h3>
  <p class="card__meta">{e(pick(c['problem_short'], lang))}</p>
  <div class="stat"><span class="stat__value">{e(pick(c['stat'][0], lang))}</span><span class="stat__label">{e(pick(c['stat'][1], lang))}</span></div>
  <p class="card__foot">{e(c['stack'])}</p>
</a>"""


def cta_band(path, lang):
    return f"""<section class="section cta-band">
  <div class="container cta-band__inner">
    <div>
      <h2>{t('cta_title', lang)}</h2>
      <p class="lead">{t('cta_lead', lang)}</p>
    </div>
    <div class="cluster">
      <a class="btn btn--primary" href="{href('contact/', path, lang)}">{t('cta_brief', lang)} <span class="arrow" aria-hidden="true">&rarr;</span></a>
      <a class="btn" href="{wa_link(lang)}" rel="noopener">{t('cta_wa', lang)}</a>
    </div>
  </div>
</section>"""


# --- Pages -------------------------------------------------------------------

def page_home(lang):
    path = ""
    r = rel_root(path, lang)
    cards = "\n".join(case_card(c, path, lang, i + 1) for i, c in enumerate(CASES))
    steps = "".join(f"<li><h3>{e(pick(s['title'], lang))}</h3><p>{e(pick(s['body'], lang))}</p></li>" for s in STEPS)
    stats = "".join(
        f'<div><span class="stat__value"{(" data-count=%s" % s[2]) if len(s) > 2 else ""}>{e(pick(s[0], lang))}</span><span class="stat__label">{e(pick(s[1], lang))}</span></div>'
        for s in T["home_stats"]["items"]
    )
    featured = [d for d in DEMOS if d.get("featured")]
    demo_cards = "".join(
        f'<div class="card demo-card reveal"><p class="label" style="margin:0">{t("demo_word", lang)} {d["n"]:02d}</p><h3 class="card__title">{e(pick(d["title"], lang))}</h3><p class="card__meta">{e(pick(d["what"], lang))}</p><p class="card__foot">{t("coming_soon", lang)}</p></div>'
        for d in featured
    )
    faq = FAQ[0]
    body = f"""<section class="section hero">
  <div class="container hero__grid">
    <div>
      {label('01', t('hero_label', lang))}
      <h1>{t('hero_title', lang)}</h1>
      <p class="lead">{t('hero_lead', lang)}</p>
      <div class="cluster hero__ctas">
        <a class="btn btn--primary" href="{href('case-studies/', path, lang)}">{t('hero_cta1', lang)} <span class="arrow" aria-hidden="true">&rarr;</span></a>
        <a class="btn" href="{wa_link(lang)}" rel="noopener">{t('cta_wa', lang)}</a>
      </div>
      <p class="hero__tagline">{t('tagline', lang)}</p>
    </div>
    <div class="photo hero__photo"><img src="{r}{SITE['photo']}" alt="{t('photo_alt', lang)}" width="400" height="500"></div>
  </div>
  <div class="container"><div class="stat-row hero__stats">{stats}</div><p class="text-3 hero__stats-note">{t('home_stats_note', lang)}</p></div>
</section>

<section class="section" id="case-studies">
  <div class="container">
    {label('02', t('nav_cases', lang))}
    <h2>{t('home_cases_title', lang)}</h2>
    <p class="lead">{t('home_cases_lead', lang)}</p>
    <div class="grid grid--2 section__body">{cards}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    {label('03', t('process_label', lang))}
    <h2>{t('process_title', lang)}</h2>
    <ol class="steps section__body">{steps}</ol>
  </div>
</section>

<section class="section">
  <div class="container">
    {label('04', t('demos_label', lang))}
    <h2>{t('demos_title', lang)}</h2>
    <p class="lead">{t('demos_lead', lang)}</p>
    <div class="grid section__body">{demo_cards}</div>
    <p class="section__more"><a class="btn btn--ghost" href="{href('projects/', path, lang)}#demos">{t('demos_all', lang)} <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
  </div>
</section>

<section class="section">
  <div class="container container--narrow">
    {label('05', t('faq_label', lang))}
    <h2>{e(pick(faq['q'], lang))}</h2>
    <p class="lead">{e(pick(faq['a'], lang))}</p>
    <p><a class="btn btn--ghost" href="{href('faq/', path, lang)}">{t('faq_all', lang)} <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
  </div>
</section>
{cta_band(path, lang)}"""
    return path, PAGES["home"]["title"][lang], PAGES["home"]["desc"][lang], "", body


def page_cases_index(lang):
    path = "case-studies/"
    cards = "\n".join(case_card(c, path, lang, i + 1) for i, c in enumerate(CASES))
    body = f"""<section class="section">
  <div class="container">
    {label('01', t('nav_cases', lang))}
    <h1>{t('cases_h1', lang)}</h1>
    <p class="lead">{t('cases_lead', lang)}</p>
    <div class="grid grid--2 section__body">{cards}</div>
  </div>
</section>
{cta_band(path, lang)}"""
    return path, PAGES["cases"]["title"][lang], PAGES["cases"]["desc"][lang], "case-studies/", body


def page_case(c, lang, idx):
    path = "case-studies/" + c["slug"] + "/"
    results = "".join(f'<div><span class="stat__value">{e(pick(v, lang))}</span><span class="stat__label">{e(pick(l, lang))}</span></div>' for v, l in c["results"])
    solution = "".join(f"<li>{e(pick(s, lang))}</li>" for s in c["solution"])
    process = "".join(f"<li>{e(pick(s, lang))}</li>" for s in c["process"])
    insight = f'<div class="callout"><p>{e(pick(c["insight"], lang))}</p></div>' if c.get("insight") else ""
    nxt = CASES[(idx + 1) % len(CASES)]
    demo_line = f'<p class="text-2">{t("case_demo_soon", lang)}</p>'
    body = f"""<article class="section case">
  <div class="container container--narrow">
    <p class="breadcrumb"><a href="{href('case-studies/', path, lang)}">{t('nav_cases', lang)}</a> / {idx + 1:02d}</p>
    {label('%02d' % (idx + 1), pick(c['sector'], lang))}
    <h1>{e(pick(c['title'], lang))}</h1>
    <p class="lead">{e(pick(c['headline'], lang))}</p>
    <dl class="case__meta">
      <div><dt>{t('case_role', lang)}</dt><dd>{e(pick(c['role'], lang))}</dd></div>
      <div><dt>{t('case_client', lang)}</dt><dd>{e(pick(c['client'], lang))}</dd></div>
      <div><dt>{t('case_stack', lang)}</dt><dd>{e(c['stack'])}</dd></div>
    </dl>
  </div>
  <div class="container"><div class="stat-row">{results}</div></div>
  <div class="container container--narrow case__body">
    <h2>{t('case_problem', lang)}</h2>
    <p>{e(pick(c['problem'], lang))}</p>
    <h2>{t('case_solution', lang)}</h2>
    <ul class="list">{solution}</ul>
    <h2>{t('case_process', lang)}</h2>
    <ol class="list list--num">{process}</ol>
    {insight}
    <h2>{t('case_try', lang)}</h2>
    {demo_line}
    <hr>
    <p class="case__next">{t('case_next', lang)} <a href="{href('case-studies/' + nxt['slug'] + '/', path, lang)}">{e(pick(nxt['title'], lang))} <span aria-hidden="true">&rarr;</span></a></p>
  </div>
</article>
{cta_band(path, lang)}"""
    return path, pick(c["title"], lang) + " · Fadli Taka", pick(c["headline"], lang), "case-studies/", body


def page_projects(lang):
    path = "projects/"
    sup = "".join(
        f'<div class="card reveal"><h3 class="card__title">{e(pick(s["title"], lang))}</h3><p class="card__meta">{e(pick(s["body"], lang))}</p>'
        + (f'<p class="card__foot"><a href="{s["link"]}" rel="noopener">{t("view_live", lang)} &rarr;</a></p>' if s.get("link") else f'<p class="card__foot">{e(s.get("stack", ""))}</p>')
        + "</div>"
        for s in SUPPORTING
    )
    groups = []
    for gkey in ("A", "B", "C", "D", "E"):
        items = [d for d in DEMOS if d["group"] == gkey]
        rows = "".join(
            f'<tr><td class="num">{d["n"]:02d}</td><td><strong>{e(pick(d["title"], lang))}</strong><br><span class="text-2">{e(pick(d["what"], lang))}</span></td><td class="nowrap">'
            + (f'<a href="{d["link"]}" rel="noopener">{t("open_demo", lang)} &rarr;</a>' if d.get("link") else f'<span class="badge">{t("coming_soon", lang)}</span>')
            + "</td></tr>"
            for d in items
        )
        groups.append(f'<h3 class="demo-group">{e(T["demo_groups"][gkey][lang])}</h3><div class="table-wrap"><table class="table"><thead><tr><th class="num">#</th><th>{t("demo_col", lang)}</th><th>{t("status_col", lang)}</th></tr></thead><tbody>{rows}</tbody></table></div>')
    body = f"""<section class="section">
  <div class="container">
    {label('01', t('nav_projects', lang))}
    <h1>{t('projects_h1', lang)}</h1>
    <p class="lead">{t('projects_lead', lang)}</p>
    <div class="grid section__body">{sup}</div>
  </div>
</section>
<section class="section" id="demos">
  <div class="container">
    {label('02', t('demos_label', lang))}
    <h2>{t('demos_title', lang)}</h2>
    <p class="lead">{t('demos_lead', lang)}</p>
    <div class="section__body stack">{''.join(groups)}</div>
  </div>
</section>
{cta_band(path, lang)}"""
    return path, PAGES["projects"]["title"][lang], PAGES["projects"]["desc"][lang], "projects/", body


def page_services(lang):
    path = "services/"
    inc = "".join(f"<li>{e(x)}</li>" for x in T["services_in"][lang])
    exc = "".join(f"<li>{e(x)}</li>" for x in T["services_out"][lang])
    body = f"""<section class="section">
  <div class="container container--narrow">
    {label('01', t('nav_services', lang))}
    <h1>{t('services_h1', lang)}</h1>
    <p class="lead">{t('services_lead', lang)}</p>
    <div class="callout"><p>{t('services_pricing_soon', lang)}</p></div>
  </div>
</section>
<section class="section">
  <div class="container grid grid--2">
    <div class="card"><h2 class="card__title">{t('services_in_title', lang)}</h2><ul class="list">{inc}</ul></div>
    <div class="card"><h2 class="card__title">{t('services_out_title', lang)}</h2><ul class="list list--muted">{exc}</ul></div>
  </div>
</section>
{cta_band(path, lang)}"""
    return path, PAGES["services"]["title"][lang], PAGES["services"]["desc"][lang], "services/", body


def page_about(lang):
    path = "about/"
    r = rel_root(path, lang)
    paras = "".join(f"<p>{e(p)}</p>" for p in T["about_body"][lang])
    nums = "".join(f"<li>{e(x)}</li>" for x in T["about_numbers"][lang])
    certs = "".join(
        f'<tr><td class="nowrap">{e(c["year"])}</td><td><strong>{e(c["title"])}</strong><br><span class="text-2">{e(c["issuer"])}</span></td></tr>'
        for c in CERTS
    )
    body = f"""<section class="section">
  <div class="container about__grid">
    <div class="photo"><img src="{r}{SITE['photo']}" alt="{t('photo_alt', lang)}" width="400" height="500"></div>
    <div>
      {label('01', t('nav_about', lang))}
      <h1>{t('about_h1', lang)}</h1>
      <div class="measure">{paras}<ul class="list">{nums}</ul><p>{t('about_close', lang)}</p></div>
    </div>
  </div>
</section>
<section class="section" id="certificates">
  <div class="container container--narrow">
    {label('02', t('certs_label', lang))}
    <h2>{t('certs_title', lang)}</h2>
    <div class="table-wrap section__body"><table class="table"><thead><tr><th>{t('year_col', lang)}</th><th>{t('cert_col', lang)}</th></tr></thead><tbody>{certs}</tbody></table></div>
    <p class="text-3">{t('certs_note', lang)}</p>
  </div>
</section>
{cta_band(path, lang)}"""
    return path, PAGES["about"]["title"][lang], PAGES["about"]["desc"][lang], "about/", body


def page_faq(lang):
    path = "faq/"
    items = "".join(f'<details class="faq"><summary>{e(pick(f["q"], lang))}</summary><p>{e(pick(f["a"], lang))}</p></details>' for f in FAQ)
    body = f"""<section class="section">
  <div class="container container--narrow">
    {label('01', t('faq_label', lang))}
    <h1>{t('faq_h1', lang)}</h1>
    <div class="section__body faq-list">{items}</div>
  </div>
</section>
{cta_band(path, lang)}"""
    return path, PAGES["faq"]["title"][lang], PAGES["faq"]["desc"][lang], "", body


def page_contact(lang):
    path = "contact/"
    thanks_url = SITE["base_url"] + ("" if lang == "en" else "id/") + "contact/thanks/"
    opts = "".join(f"<option>{e(o)}</option>" for o in T["form_types"][lang])
    budgets = "".join(f"<option>{e(o)}</option>" for o in T["form_budgets"][lang])
    body = f"""<section class="section">
  <div class="container contact__grid">
    <div>
      {label('01', t('nav_contact', lang))}
      <h1>{t('contact_h1', lang)}</h1>
      <p class="lead">{t('contact_lead', lang)}</p>
      <ul class="contact__direct">
        <li><span class="label" style="margin:0">Email</span><a href="mailto:{SITE['email']}">{SITE['email']}</a></li>
        <li><span class="label" style="margin:0">WhatsApp</span><a href="{wa_link(lang)}" rel="noopener">{SITE['wa_display']}</a></li>
      </ul>
      <p class="text-3">{t('contact_note', lang)}</p>
    </div>
    <form class="card form-brief" action="https://formsubmit.co/{SITE['email']}" method="POST">
      <h2 class="card__title">{t('form_title', lang)}</h2>
      <input type="hidden" name="_subject" value="{t('form_subject', lang)}">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_next" value="{thanks_url}">
      <input type="hidden" name="_language" value="{lang}">
      <input type="text" name="_honey" class="sr-only" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="stack">
        <div class="field"><label for="f-name">{t('form_name', lang)}</label><input class="input" id="f-name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="f-org">{t('form_org', lang)}</label><input class="input" id="f-org" name="organization" autocomplete="organization" placeholder="{t('form_org_ph', lang)}"></div>
        <div class="field"><label for="f-email">Email</label><input class="input" id="f-email" name="email" type="email" required autocomplete="email"></div>
        <div class="field"><label for="f-wa">WhatsApp</label><input class="input" id="f-wa" name="whatsapp" type="tel" autocomplete="tel" placeholder="0812 3456 7890"></div>
        <div class="field"><label for="f-type">{t('form_type', lang)}</label><select class="select" id="f-type" name="project_type">{opts}</select></div>
        <div class="field"><label for="f-budget">{t('form_budget', lang)}</label><select class="select" id="f-budget" name="budget">{budgets}</select></div>
        <div class="field"><label for="f-msg">{t('form_msg', lang)}</label><textarea class="textarea" id="f-msg" name="message" required placeholder="{t('form_msg_ph', lang)}"></textarea></div>
        <button class="btn btn--primary" type="submit">{t('form_send', lang)} <span class="arrow" aria-hidden="true">&rarr;</span></button>
        <p class="field__hint">{t('form_privacy', lang)}</p>
      </div>
    </form>
  </div>
</section>"""
    return path, PAGES["contact"]["title"][lang], PAGES["contact"]["desc"][lang], "contact/", body


def page_thanks(lang):
    path = "contact/thanks/"
    body = f"""<section class="section">
  <div class="container container--narrow">
    {label('✓', t('thanks_label', lang))}
    <h1>{t('thanks_h1', lang)}</h1>
    <p class="lead">{t('thanks_lead', lang)}</p>
    <div class="cluster"><a class="btn btn--primary" href="{href('case-studies/', path, lang)}">{t('hero_cta1', lang)}</a><a class="btn" href="{wa_link(lang)}" rel="noopener">{t('cta_wa', lang)}</a></div>
  </div>
</section>"""
    return path, t("thanks_h1", lang) + " · Fadli Taka", t("thanks_lead", lang), "contact/", body


def write(page, lang):
    path, title, desc, active, body = page
    html_doc = head(title, desc, path, lang) + header(path, lang, active) + body + "\n" + footer(path, lang)
    if path == "contact/thanks/":
        html_doc = html_doc.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)
    f = out_path(path, lang)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html_doc, encoding="utf-8")
    return f.relative_to(ROOT)


def write_404():
    """GitHub Pages serves /404.html for any missing path, so it uses absolute site URLs."""
    b = SITE["base_url"]
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page not found · Fadli Taka</title>
<link rel="icon" href="{b}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{b}assets/css/tokens.css">
<link rel="stylesheet" href="{b}assets/css/base.css">
<link rel="stylesheet" href="{b}assets/css/components.css">
<link rel="stylesheet" href="{b}assets/css/site.css">
</head>
<body>
<main class="section"><div class="container container--narrow">
<p class="label"><span class="label__num">404</span> / Not found</p>
<h1>This page doesn't exist.</h1>
<p class="lead">The link may be old, or the demo isn't published yet.</p>
<p lang="id" class="text-2">Halaman ini tidak ada. Tautannya mungkin sudah lama, atau demonya belum terbit.</p>
<div class="cluster"><a class="btn btn--primary" href="{b}">Go to home</a><a class="btn" href="{b}id/">Ke beranda (ID)</a></div>
</div></main>
</body>
</html>
"""
    (ROOT / "404.html").write_text(doc, encoding="utf-8")


def main():
    written = []
    for lang in LANGS:
        pages = [page_home(lang), page_cases_index(lang)]
        pages += [page_case(c, lang, i) for i, c in enumerate(CASES)]
        pages += [page_projects(lang), page_services(lang), page_about(lang), page_faq(lang), page_contact(lang), page_thanks(lang)]
        written += [write(p, lang) for p in pages]
    write_404()
    print(len(written) + 1, "pages written")


if __name__ == "__main__":
    main()
