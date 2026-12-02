# fadlitaka

Portfolio of Fadli Taka plus 25 interactive demos, live at https://t4ka-cloud.github.io/fadlitaka/. Static HTML, CSS and vanilla JS on GitHub Pages. No build step, no framework, no server.

## Structure

```
assets/css/   tokens.css (brand variables) · base.css · components.css · demo.css
assets/js/    site.js (menu, scroll reveal, counters) · demo-kit.js (shared demo shell)
assets/fonts/ Plus Jakarta Sans + JetBrains Mono, self-hosted (SIL OFL, licenses included)
assets/img/   photo and screenshots
data/dummy/   shared fictional dataset used by every demo
demo/<slug>/  one folder per demo; copy demo/_template/ to start
styleguide/   design system page (noindex, not in the menu)
tools/        generate_dummy.py
```

## Run locally

Demos load JSON with fetch(), so open the site through a local server, not by double-clicking:

```
python3 -m http.server 8000
```

Then open http://localhost:8000/styleguide/ and http://localhost:8000/demo/_template/

All paths are relative, so the site works both at a sub-path (`/fadlitaka/`) and on a custom domain.

## Rules for every demo

- Banner "Demo · dummy data", a list of what the demo leaves out, and a Reset button (all added by `DemoKit.init`).
- Works on phone and laptop; printable when it makes sense (`printable: true`).
- Only fictional data. Visitor changes stay in localStorage (`ft-demo:<slug>:*`) and Reset removes them.
- For large files, keep the dummy file untouched and store only additions with `DemoKit.local("added", [])`.

## Dummy data

`python3 tools/generate_dummy.py` rebuilds `data/dummy/*.json`. The seed is fixed, so the output is always the same.

| File | Contents |
|---|---|
| institution.json | Nusa Sakura Training Center (fictional LPK) |
| camps.json | 4 boarding camps |
| teachers.json | 16 teachers |
| classes.json | 18 classes (online, boarding, pre-departure), Jan–Dec 2026 |
| companies.json / unions.json | 32 fictional Japanese companies under 6 unions |
| participants.json | 420 registrants: source (UTM), stage, withdrawal, documents, class, camp, company |
| invoices.json | monthly tuition for 6 months with reminder dates |
| regions.json | real province and regency codes for decoding NIKs |
| meta.json | counts, stage list, document list |

NIKs follow the real format (regency code, birth date, +40 for women) but every serial starts with 9, and all phone numbers use the unused +62 800 prefix.
