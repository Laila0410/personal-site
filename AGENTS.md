# Agent notes

## Scope

Build and check the trilingual static site in this folder. The public biography must stay inside facts Laila supplied: KBTU SITE Information Systems, third year, group 24BD, 2024–2028, Almaty; School-Gymnasium No. 25 named after T. Ryskulov, Shymkent, 2018–2024; School No. 28 named after Fariza Ongarsynova, Shymkent, 2014–2018; internships at AlfaCenter and Umay, both 10 June 2026 – 10 July 2026; MathWay, Chess AI Trainer, and Python/Pygame games. Do not invent a public URL for the games.

## Do not add

- GPA or any grade
- Phone number, home address, student ID `24B032051`, or scans of documents
- A cosmetic login
- A server that stores contact messages
- Remote fonts, paid hosting, or a copied layout from mihaileric.com, lexfridman.com, or karpathy.ai

## Commands

```bash
python3 build_site.py
python3 -m unittest tests.test_site -v
```

## Conventions

- Copy lives in `site_content.py`. Validation limits live in `contact_rules.py`.
- `build_site.py` writes `public/`.
- A language link points at the same page in `kk/`, `ru/`, or `en/`.
- External links use `target="_blank"` and `rel="noopener noreferrer"`.
- Keep Kazakh, Russian, and English keys in parallel.

## Acceptance

- Home, education, projects, activities, and contact exist in all three languages.
- Education names KBTU, the major, both schools, and six subjects.
- Activities name the internships, the Elbasy medal, ICPC, football, YouTube, and the master’s / EdTech plan.
- The contact form rejects a short name, a bad email, and a message under 10 characters, and it does not post the message.
- `python3 -m unittest tests.test_site` passes.
