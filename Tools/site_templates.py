"""HTML templates for energy.referencedata.eu.

Templates are filled with str.format(). CSS and JS live in their own
constants and are inserted as values, so they don't need doubled braces.
"""

GITHUB_URL = "https://github.com/entsoe/EnergyReferenceData"

ANALYTICS = """
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-L1R5VF4NBS"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());
      gtag('config', 'G-L1R5VF4NBS');
    </script>"""

META = """
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="This project aims to create common reference data for energy-related business processes using SKOS, DCAT, and CIM.">
    <meta name="keywords" content="reference data, energy, SKOS, DCAT, CIM, rdf, cim, dcat, skos, entso-e, codelists, EIC, CGMES, meter reading">
    <meta name="robots" content="index,follow">
    <meta name="dc.language" content="en">
    <meta name="dc.title" content="Energy Reference Data SKOS Concept Schemes">
    <meta name="dc.description" content="This project aims to create common reference data for energy-related business processes using SKOS, DCAT, and CIM.">
    <meta name="dc.subject" content="reference data, energy, SKOS, DCAT, CIM, rdf, cim, dcat, skos, entso-e, codelists, EIC, CGMES, meter reading">
    <meta name="theme-color" content="#1c3968">
    <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%231c3968'/%3E%3Cpath d='M18 4 8 18h7l-2 10 11-15h-7z' fill='%23fcc40f'/%3E%3C/svg%3E">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Lato:wght@700;900&family=Open+Sans:wght@300;400;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">"""

CSS = """
:root {
  /* ENTSO-E palette: docs.entsoe.eu/ee-base/brand */
  --ink: #1c3968;        /* Blue, primary */
  --ink-2: #142b52;
  --paper: #f3f6f9;
  --card: #ffffff;
  --line: #dde4ec;
  --muted: #5a6577;
  --text: #0a0a0a;       /* Base Black */
  --volt: #fcc40f;       /* ENTSO-E Yellow, highlights */
  --teal: #4ea0aa;       /* Blue Green, secondary */
  --cool: #23618e;       /* ENTSO-E Cool Blue */
  --volt-soft: #e3f1f3;
  --volt-ink: #23618e;
  --radius: 14px;
  --mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  --head: "Lato", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --sans: "Open Sans", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html { scroll-behavior: smooth; }
body {
  margin: 0; font-family: var(--sans); color: var(--text);
  background: var(--paper); line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}
a { color: inherit; }
.wrap { max-width: 1240px; margin: 0 auto; padding: 0 28px; }

/* ---------- top bar ---------- */
.topbar {
  position: sticky; top: 0; z-index: 20;
  background: rgba(20,43,82,.88); backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(255,255,255,.07);
}
.topbar .wrap { display: flex; align-items: center; justify-content: space-between; height: 60px; }
.brand { display: flex; align-items: center; gap: 10px; color: #fff; text-decoration: none; font-weight: 700; letter-spacing: -.01em; }
.brand-mark { width: 28px; height: 28px; border-radius: 8px; background: var(--volt); display: grid; place-items: center; }
.brand-mark svg { width: 16px; height: 16px; }
.brand small { font-weight: 500; color: rgba(255,255,255,.5); margin-left: 4px; }
.gh {
  display: inline-flex; align-items: center; gap: 8px; color: rgba(255,255,255,.85);
  text-decoration: none; font-size: 14px; font-weight: 500;
  padding: 7px 12px; border-radius: 999px; border: 1px solid rgba(255,255,255,.15);
  transition: background .15s, border-color .15s;
}
.gh:hover { background: rgba(255,255,255,.08); border-color: rgba(255,255,255,.3); }
.gh img { width: 18px; height: 18px; }

/* ---------- hero ---------- */
.hero {
  position: relative; overflow: hidden; color: #fff; background: linear-gradient(160deg, #1c3968 0%, #172f58 55%, #23618e 130%);
  padding: 84px 0 120px;
}
.hero::before {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background-image:
    linear-gradient(rgba(255,255,255,.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.045) 1px, transparent 1px);
  background-size: 48px 48px;
  mask-image: radial-gradient(ellipse 80% 90% at 70% 10%, #000 30%, transparent 75%);
}
.hero::after {
  content: ""; position: absolute; width: 720px; height: 720px; right: -180px; top: -320px;
  background: radial-gradient(circle, rgba(78,160,170,.35), transparent 62%);
  pointer-events: none;
}
.hero .wrap { position: relative; z-index: 1; }
.eyebrow {
  display: inline-flex; align-items: center; gap: 8px;
  font-size: 12px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase;
  color: var(--volt);
}
.eyebrow::before { content: ""; width: 7px; height: 7px; border-radius: 50%; background: var(--volt); box-shadow: 0 0 0 4px rgba(252,196,15,.22); }
.hero h1, .card h2, .stat b, .brand {
  font-family: var(--head);
}
.hero h1 {
  margin: 18px 0 16px; font-size: clamp(40px, 6vw, 76px); line-height: 1.02;
  letter-spacing: -.02em; font-weight: 900; max-width: 14ch;
}
.hero h1 em { font-style: normal; color: var(--volt); }
.hero p.lead { max-width: 60ch; font-size: 18px; color: rgba(255,255,255,.7); margin: 0; }
.standards { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 26px; }
.standards span {
  font-family: var(--mono); font-size: 12.5px; color: rgba(255,255,255,.8);
  padding: 5px 10px; border-radius: 6px; background: rgba(255,255,255,.06);
  border: 1px solid rgba(255,255,255,.1);
}
.stats { display: grid; grid-template-columns: repeat(3, minmax(0, 200px)); gap: 40px; margin-top: 54px; }
.stat b { display: block; font-size: 38px; font-weight: 800; letter-spacing: -.03em; line-height: 1; }
.stat span { display: block; margin-top: 8px; font-size: 13px; color: rgba(255,255,255,.55); }

/* ---------- toolbar ---------- */
.toolbar {
  position: relative; z-index: 2; margin-top: -32px;
  display: flex; gap: 12px; align-items: center; flex-wrap: wrap;
  background: var(--card); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 10px; box-shadow: 0 18px 40px -20px rgba(28,57,104,.3);
}
.search { flex: 1 1 320px; position: relative; }
.search svg { position: absolute; left: 14px; top: 50%; transform: translateY(-50%); width: 18px; height: 18px; color: var(--muted); }
.search input {
  width: 100%; border: 0; outline: 0; background: transparent;
  font: inherit; font-size: 16px; padding: 12px 12px 12px 42px; color: var(--text);
}
.search kbd {
  position: absolute; right: 12px; top: 50%; transform: translateY(-50%);
  font-family: var(--mono); font-size: 11px; color: var(--muted);
  border: 1px solid var(--line); border-radius: 5px; padding: 2px 6px; background: var(--paper);
}
.chips { display: flex; gap: 6px; flex-wrap: wrap; }
.chip {
  font: inherit; font-size: 14px; font-weight: 500; cursor: pointer;
  border: 1px solid var(--line); background: var(--paper); color: var(--text);
  padding: 8px 14px; border-radius: 999px; transition: all .15s;
}
.chip:hover { border-color: var(--teal); }
.chip[aria-pressed="true"] { background: var(--ink); border-color: var(--ink); color: #fff; }
.result-count { font-size: 13px; color: var(--muted); padding: 0 8px; white-space: nowrap; }

/* ---------- scheme cards ---------- */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 18px; margin: 28px 0 72px; }
.card {
  position: relative; display: flex; flex-direction: column;
  background: var(--card); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 22px 22px 18px; transition: transform .18s, box-shadow .18s, border-color .18s;
}
.card:hover { transform: translateY(-3px); border-color: #c6d3e0; box-shadow: 0 22px 40px -24px rgba(28,57,104,.3); }
.card::before {
  content: ""; position: absolute; left: 22px; right: 22px; top: -1px; height: 3px;
  border-radius: 0 0 3px 3px; background: var(--teal); transform: scaleX(0); transform-origin: left;
  transition: transform .25s;
}
.card:hover::before { transform: scaleX(1); }
.card-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 14px; }
.kind {
  font-size: 11.5px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase;
  color: var(--muted);
}
.kind.codelist { color: var(--cool); }
.kind.test { color: #8a5a00; }
.version {
  font-family: var(--mono); font-size: 12px; font-weight: 500;
  padding: 3px 8px; border-radius: 6px; background: var(--paper); border: 1px solid var(--line);
}
.card h2 { margin: 0; font-size: 21px; letter-spacing: -.02em; line-height: 1.2; overflow-wrap: anywhere; }
.card h2 a { text-decoration: none; }
.card h2 a::after { content: ""; position: absolute; inset: 0; border-radius: var(--radius); }
.card .def { margin: 8px 0 18px; color: var(--muted); font-size: 15px; flex: 1; }
.card-meta { display: flex; gap: 18px; font-size: 13px; color: var(--muted); margin-bottom: 14px; }
.card-meta b { color: var(--text); font-weight: 600; }
.card-foot {
  display: flex; justify-content: space-between; align-items: center; gap: 10px;
  padding-top: 14px; border-top: 1px dashed var(--line);
}

/* identifiers & format pills (shared) */
.ident {
  position: relative; z-index: 1; display: inline-flex; align-items: center; gap: 6px; min-width: 0;
  font-family: var(--mono); font-size: 12px; color: var(--muted);
  background: none; border: 0; padding: 4px 6px; margin-left: -6px; border-radius: 6px; cursor: copy;
  max-width: 100%;
}
.ident svg { flex-shrink: 0; }
.ident span { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.ident:hover { background: var(--paper); color: var(--text); }
.ident.copied { color: #0a7a3d; }
.formats { position: relative; z-index: 1; display: flex; gap: 4px; flex-shrink: 0; }
.formats a {
  font-family: var(--mono); font-size: 11.5px; font-weight: 500; text-decoration: none;
  padding: 4px 8px; border-radius: 6px; border: 1px solid var(--line); color: var(--text);
  background: var(--card); transition: all .15s; white-space: nowrap;
}
.formats a:hover { background: var(--ink); border-color: var(--ink); color: #fff; }

.empty { display: none; text-align: center; padding: 60px 0 100px; color: var(--muted); }

/* ---------- scheme / collection page ---------- */
.hero.compact { padding: 44px 0 92px; }
.crumbs { font-size: 14px; color: rgba(255,255,255,.55); }
.crumbs a { color: rgba(255,255,255,.8); text-decoration: none; }
.crumbs a:hover { color: var(--volt); }
.hero.compact h1 { font-size: clamp(32px, 4.6vw, 54px); max-width: none; overflow-wrap: anywhere; margin-top: 14px; }
.facts { display: flex; flex-wrap: wrap; gap: 10px 28px; margin-top: 26px; font-size: 14px; color: rgba(255,255,255,.6); }
.facts b { color: #fff; font-weight: 600; }
.facts code { font-family: var(--mono); font-size: 13px; color: rgba(255,255,255,.85); }
.downloads { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 28px; }
.downloads a {
  display: inline-flex; align-items: center; gap: 8px; text-decoration: none;
  font-size: 14px; font-weight: 600; color: #fff;
  padding: 10px 16px; border-radius: 10px; border: 1px solid rgba(255,255,255,.18);
  transition: all .15s;
}
.downloads a:first-child { background: var(--volt); color: var(--ink); border-color: var(--volt); }
.downloads a:hover { transform: translateY(-1px); border-color: rgba(255,255,255,.45); }
.downloads a:first-child:hover { border-color: var(--volt); filter: brightness(1.05); }
.downloads svg { width: 16px; height: 16px; }

.table-card {
  margin: 22px 0 72px; background: var(--card); border: 1px solid var(--line);
  border-radius: var(--radius); overflow: hidden;
}
.table-scroll { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: 14.5px; }
thead th {
  position: sticky; top: 0; z-index: 1; background: #f7f9fb;
  text-align: left; font-size: 11.5px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase;
  color: var(--muted); padding: 12px 18px; border-bottom: 1px solid var(--line);
}
tbody td { padding: 14px 18px; border-bottom: 1px solid #e9eef3; vertical-align: top; }
tbody tr:last-child td { border-bottom: 0; }
tbody tr { transition: background .12s; }
tbody tr:hover { background: #f5f9fb; }
td.label a { font-weight: 600; text-decoration: none; }
td.label a:hover { color: var(--cool); text-decoration: underline; text-underline-offset: 3px; }
td.def { color: #3d4354; max-width: 60ch; }
td.id { width: 1%; }
td.id .ident { max-width: 320px; }
td.fmt { width: 1%; }
td.uri { font-family: var(--mono); font-size: 12.5px; color: var(--muted); overflow-wrap: anywhere; }
.ns {
  display: inline-block; font-family: var(--mono); font-size: 11.5px; padding: 2px 7px; border-radius: 5px;
  background: var(--volt-soft); color: var(--volt-ink); white-space: nowrap;
}

/* ---------- footer ---------- */
footer { border-top: 1px solid var(--line); padding: 36px 0 48px; color: var(--muted); font-size: 14px; }
footer .wrap { display: flex; justify-content: space-between; gap: 20px; flex-wrap: wrap; }
footer a { color: var(--text); font-weight: 500; text-decoration: none; }
footer a:hover { color: var(--cool); }

.toast {
  position: fixed; left: 50%; bottom: 28px; transform: translate(-50%, 20px); opacity: 0;
  background: var(--ink); color: #fff; font-size: 14px; padding: 10px 16px; border-radius: 10px;
  transition: all .2s; pointer-events: none; z-index: 50;
}
.toast.show { opacity: 1; transform: translate(-50%, 0); }

@media (max-width: 720px) {
  .wrap { padding: 0 18px; }
  .hero { padding: 56px 0 96px; }
  .stats { gap: 18px; grid-template-columns: repeat(3, 1fr); }
  .stat b { font-size: 28px; }
  .grid { grid-template-columns: 1fr; }
  .search kbd { display: none; }
  td.def { min-width: 240px; }
}
@media (prefers-reduced-motion: reduce) { * { transition: none !important; scroll-behavior: auto !important; } }
"""

# Copy-to-clipboard for identifiers, "/" focuses search, and live filtering.
JS = """
(function () {
  var toast = document.querySelector('.toast');
  var timer;
  function notify(msg) {
    if (!toast) return;
    toast.textContent = msg; toast.classList.add('show');
    clearTimeout(timer); timer = setTimeout(function () { toast.classList.remove('show'); }, 1400);
  }
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('.ident');
    if (!btn) return;
    e.preventDefault(); e.stopPropagation();
    var value = btn.getAttribute('data-copy') || btn.textContent.trim();
    navigator.clipboard.writeText(value).then(function () {
      btn.classList.add('copied'); notify('Identifier copied');
      setTimeout(function () { btn.classList.remove('copied'); }, 1200);
    });
  });

  var input = document.getElementById('q');
  if (!input) return;
  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && document.activeElement !== input) { e.preventDefault(); input.focus(); }
    if (e.key === 'Escape' && document.activeElement === input) { input.value = ''; apply(); input.blur(); }
  });

  var items = Array.prototype.slice.call(document.querySelectorAll('[data-item]'));
  var haystack = items.map(function (el) { return el.textContent.toLowerCase(); });
  var kinds = items.map(function (el) { return el.getAttribute('data-kind') || ''; });
  var count = document.getElementById('count');
  var empty = document.querySelector('.empty');
  var unit = count ? count.getAttribute('data-unit') : '';
  var kind = '';

  var chips = document.querySelectorAll('.chip');
  Array.prototype.forEach.call(chips, function (chip) {
    chip.addEventListener('click', function () {
      Array.prototype.forEach.call(chips, function (c) { c.setAttribute('aria-pressed', 'false'); });
      chip.setAttribute('aria-pressed', 'true');
      kind = chip.getAttribute('data-filter');
      apply();
    });
  });

  function apply() {
    var terms = input.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);
    var shown = 0;
    for (var i = 0; i < items.length; i++) {
      var ok = (!kind || kinds[i] === kind);
      for (var t = 0; ok && t < terms.length; t++) ok = haystack[i].indexOf(terms[t]) !== -1;
      items[i].hidden = !ok;
      if (ok) shown++;
    }
    if (count) count.textContent = (shown === items.length ? shown.toLocaleString('en') : shown.toLocaleString('en') + ' of ' + items.length.toLocaleString('en')) + ' ' + unit;
    if (empty) empty.style.display = shown ? 'none' : 'block';
  }
  var debounce;
  input.addEventListener('input', function () {
    clearTimeout(debounce);
    debounce = setTimeout(apply, items.length > 5000 ? 180 : 0);
  });
  apply();
})();
"""

BOLT = '<svg viewBox="0 0 24 24" fill="#1c3968"><path d="M13.5 2 4 14h6.5L9 22l11-13h-6.8z"/></svg>'
SEARCH_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
DOWNLOAD_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M5 20h14"/></svg>'
COPY_ICON = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>'


def topbar(root):
    return f"""
    <nav class="topbar">
      <div class="wrap">
        <a class="brand" href="{root}"><span class="brand-mark">{BOLT}</span>Energy Reference Data</a>
        <a class="gh" href="{GITHUB_URL}" target="_blank" rel="noopener">
          <img src="{root}github-mark-white.svg" alt="">GitHub
        </a>
      </div>
    </nav>"""


def footer():
    return f"""
    <footer>
      <div class="wrap">
        <span>Open reference data for energy business processes &middot; SKOS &middot; DCAT &middot; CIM</span>
        <span><a href="{GITHUB_URL}" target="_blank" rel="noopener">Source &amp; issues on GitHub &rarr;</a></span>
      </div>
    </footer>
    <div class="toast" role="status" aria-live="polite"></div>"""


def page(title, body, root="", head_extra=""):
    return f"""<!DOCTYPE html>
<html lang="en" xmlns:dcat="http://www.w3.org/ns/dcat#" xmlns:skos="http://www.w3.org/2004/02/skos/core#" xmlns:dcterms="http://purl.org/dc/terms/">
  <head>{head_extra}{ANALYTICS}{META}
    <title>{title}</title>
    <style>{CSS}</style>
  </head>
  <body>{topbar(root)}{body}{footer()}
    <script>{JS}</script>
  </body>
</html>
"""


redirect_html_template = """<!DOCTYPE html>
<html>
    <head>
        <link rel="alternate" type="application/rdf+xml" href="../{identifier}.rdf" title="RDF/XML" />
        <link rel="alternate" type="application/ld+json" href="../{identifier}.jsonld" title="JSON-LD" />
        <link rel="alternate" type="text/turtle" href="../{identifier}.ttl" title="Turtle" />
        <!-- Google tag (gtag.js) -->
        <script async src="https://www.googletagmanager.com/gtag/js?id=G-L1R5VF4NBS"></script>
        <script>
          window.dataLayer = window.dataLayer || [];
          function gtag(){{dataLayer.push(arguments);}}
          gtag('js', new Date());
          gtag('config', 'G-L1R5VF4NBS');
        </script>
        <meta http-equiv="refresh" content="0; url=../{identifier}.rdf" />
    </head>
    <body></body>
</html>"""


# ---------------------------------------------------------------- front page

frontpage_body_template = """
    <header class="hero">
      <div class="wrap">
        <span class="eyebrow">Open reference data</span>
        <h1>The shared vocabulary of the <em>power system.</em></h1>
        <p class="lead">Common reference data for energy-related business processes &mdash; codelists, identifiers and settings published as linked data, ready to drop into your models and messages.</p>
        <div class="standards"><span>SKOS</span><span>DCAT</span><span>IEC CIM</span><span>CGMES</span><span>EIC</span></div>
        <div class="stats">
          <div class="stat"><b>{scheme_count}</b><span>concept schemes</span></div>
          <div class="stat"><b>{concept_count}</b><span>concepts</span></div>
          <div class="stat"><b>3</b><span>formats: RDF/XML, JSON-LD, Turtle</span></div>
        </div>
      </div>
    </header>
    <main class="wrap">
      <div class="toolbar">
        <label class="search">{search_icon}
          <input id="q" type="search" placeholder="Search schemes, definitions, identifiers&hellip;" autocomplete="off" aria-label="Search concept schemes">
          <kbd>/</kbd>
        </label>
        <div class="chips" role="group" aria-label="Filter">
          <button class="chip" data-filter="" aria-pressed="true">All</button>
          <button class="chip" data-filter="codelist" aria-pressed="false">ENTSO-E codelists</button>
          <button class="chip" data-filter="reference" aria-pressed="false">Reference data</button>
          <button class="chip" data-filter="test" aria-pressed="false">Test data</button>
        </div>
        <span class="result-count" id="count" data-unit="schemes"></span>
      </div>
      <section class="grid">
        {rows}
      </section>
      <p class="empty">No concept scheme matches that search.</p>
    </main>"""

table_row_html_template = """
        <article class="card" data-item data-kind="{kind}" typeof="skos:ConceptScheme dcat:Dataset">
          <div class="card-top">
            <span class="kind {kind}">{kind_label}</span>
            <span class="version" title="Version">v<span property="dcat:version">{version}</span></span>
          </div>
          <h2 property="skos:prefLabel"><a href="{path}/">{prefLabel}</a></h2>
          <p class="def" property="skos:definition" lang="en">{definition}</p>
          <div class="card-meta">
            <span><b>{concept_count}</b> {concept_unit}</span>
            <span>Updated <b><time property="dcterms:modified" content="{modified}" datetime="{modified_date}">{modified_display}</time></b></span>
          </div>
          <div class="card-foot">
            <button class="ident" data-copy="{identifier}" title="Copy identifier">{copy_icon}<span property="dcterms:identifier">{identifier}</span></button>
            <div class="formats">
              <a href="{path}.rdf" title="Download RDF/XML">RDF</a>
              <a href="{path}.jsonld" title="Download JSON-LD">JSON-LD</a>
              <a href="{path}.ttl" title="Download Turtle">TTL</a>
            </div>
          </div>
        </article>"""


# ---------------------------------------------------------- concept scheme

def scheme_hero(meta, kicker):
    return f"""
    <header class="hero compact">
      <div class="wrap">
        <div class="crumbs"><a href="{meta.get('root', '../')}">All schemes</a> &nbsp;/&nbsp; {kicker}</div>
        <h1 property="skos:prefLabel">{meta['prefLabel']}</h1>
        <p class="lead" property="skos:definition" lang="en">{meta['definition']}</p>
        <div class="facts">
          <span><b>{meta['concept_count']}</b> {meta['concept_unit']}</span>
          <span>Version <b property="dcat:version">{meta['version']}</b></span>
          <span>Updated <b><time property="dcterms:modified" content="{meta['modified']}" datetime="{meta['modified_date']}">{meta['modified_display']}</time></b></span>
          <span>ID <code property="dcterms:identifier">{meta['identifier']}</code></span>
        </div>
        <div class="downloads">
          <a href="{meta.get('root', '../')}{meta['path']}.rdf">{DOWNLOAD_ICON}RDF/XML</a>
          <a href="{meta.get('root', '../')}{meta['path']}.jsonld">{DOWNLOAD_ICON}JSON-LD</a>
          <a href="{meta.get('root', '../')}{meta['path']}.ttl">{DOWNLOAD_ICON}Turtle</a>
        </div>
      </div>
    </header>"""


def table_section(head_cells, rows, placeholder, unit):
    return f"""
    <main class="wrap">
      <div class="toolbar">
        <label class="search">{SEARCH_ICON}
          <input id="q" type="search" placeholder="{placeholder}" autocomplete="off" aria-label="Filter">
          <kbd>/</kbd>
        </label>
        <span class="result-count" id="count" data-unit="{unit}"></span>
      </div>
      <div class="table-card">
        <div class="table-scroll">
          <table>
            <thead><tr>{head_cells}</tr></thead>
            <tbody>{rows}
            </tbody>
          </table>
        </div>
      </div>
      <p class="empty">Nothing matches that filter.</p>
    </main>"""


def concept_scheme_page(meta, concept_rows):
    path = meta["path"]
    root = meta.get("root", "../")
    head_extra = f"""
    <link rel="alternate" type="application/rdf+xml" href="{root}{path}.rdf" title="RDF/XML" />
    <link rel="alternate" type="application/ld+json" href="{root}{path}.jsonld" title="JSON-LD" />
    <link rel="alternate" type="text/turtle" href="{root}{path}.ttl" title="Turtle" />"""
    unit = meta.get("concept_unit", "concepts")
    if unit in ("concept", "resource"):
        unit += "s"
    body = f"""
    <div typeof="skos:ConceptScheme dcat:Dataset">{scheme_hero(meta, meta['kind_label'])}</div>""" + table_section(
        meta.get("head_cells", '<th>Label</th><th>Definition</th><th>Identifier</th><th>Formats</th>'),
        concept_rows,
        f"Filter {meta['concept_count']} {unit} by label, definition or identifier&hellip;",
        unit,
    )
    return page(f"{meta['prefLabel']} &middot; Energy Reference Data", body, root, head_extra)


concept_table_row_html_template = """
<tr data-item typeof="skos:Concept"><td class="label" property="skos:prefLabel"><a href="{url}.rdf">{prefLabel}</a></td><td class="def" property="skos:definition" lang="en">{definition}</td><td class="id"><button class="ident" title="Copy identifier"><span property="dcterms:identifier">{identifier}</span></button></td><td class="fmt"><div class="formats"><a href="{url}.rdf">RDF</a><a href="{url}.jsonld">JSON-LD</a><a href="{url}.ttl">TTL</a></div></td></tr>"""


# A general RDF resource (activity, license, profile, ...) in a reference dataset.
resource_table_row_html_template = """
<tr data-item><td class="label"><a href="{url}">{prefLabel}</a> <span class="ns">{type}</span></td><td class="def">{definition}</td><td class="id"><button class="ident" title="Copy URI"><span>{identifier}</span></button></td><td class="fmt"><div class="formats"><a href="{url}.rdf">RDF</a><a href="{url}.jsonld">JSON-LD</a><a href="{url}.ttl">TTL</a></div></td></tr>"""


# A resource defined outside energy.referencedata.eu: linked, no download pills.
resource_table_row_external_html_template = """
<tr data-item><td class="label"><a href="{url}" rel="noopener">{prefLabel}</a> <span class="ns">{type}</span></td><td class="def">{definition}</td><td class="id"><button class="ident" title="Copy URI"><span>{identifier}</span></button></td><td class="fmt"></td></tr>"""


# --------------------------------------------------------------- collection

collection_table_row_html_template = """
<tr data-item><td class="label"><a href="{url}">{label}</a></td><td><span class="ns">{namespace}</span></td><td class="uri">{url}</td></tr>"""


def collection_page(meta, member_rows):
    body = f"""
    <div typeof="dcat:Dataset">{scheme_hero(meta, 'Reference collection')}</div>""" + table_section(
        '<th>Property</th><th>Namespace</th><th>URI</th>',
        member_rows,
        f"Filter {meta['concept_count']} properties&hellip;",
        "properties",
    )
    return page(f"{meta['prefLabel']} &middot; Reference Collection &middot; Energy Reference Data", body, "../")


def frontpage(rows, scheme_count, concept_count):
    body = frontpage_body_template.format(
        rows=rows,
        scheme_count=scheme_count,
        concept_count=concept_count,
        search_icon=SEARCH_ICON,
    )
    return page("Energy Reference Data &middot; SKOS Concept Schemes", body, "")
