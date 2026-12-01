# Laila Taubay — personal site

Static personal website for KBTU Software Engineering, Teacher-Supervised Individual Study 01. The pages are in Kazakh, Russian, and English.

## Scope

Public pages cover a short introduction, KBTU and the schools in Shymkent, completed subjects, projects, internships, achievements, plans, and a contact page with a privacy note. Grades, a phone number, a home address, and the student ID are not published.

## Commands

```bash
python3 build_site.py
python3 -m unittest tests.test_site -v
python3 -m http.server 8765 --directory public
```

Edit `site_content.py`, `assets/site.css`, or `assets/contact.js`, then run the build again. Do not hand-edit `public/`. The generator overwrites it.

## Deploy

Upload the contents of `public/` to the document root of a free InfinityFree subdomain. In the InfinityFree client area, turn on the free SSL certificate and open the `https://` address. Do not buy a host or a domain. The account password stays out of this repository and out of the submission.

## Licence

The page text is Laila Taubay's. The generator, tests, CSS, and JavaScript were written for this assignment and use only the Python standard library at build time. The browser pages do not load a CSS framework, an icon font, or a remote font.
