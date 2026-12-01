# T3. Design

## Sitemap

`index.html` asks for a language, then each language has `index.html`, `education.html`, `projects.html`, `activities.html`, and `contact.html`. `404.html` returns the visitor to one of the three home pages. The footer on every main page links to the privacy heading on the contact page.

## Wireframes

Low-fidelity desktop and mobile wireframes of the home page are in `docs/wireframes/home-desktop.svg` and `docs/wireframes/home-mobile.svg`. Inner pages keep the same header and stack their sections in one column.

## Diagrams

Editable Mermaid sources:

- `docs/diagrams/sequence-contact.mmd` — contact sequence
- `docs/diagrams/components.mmd` — component diagram

## Architecture

`site_content.py` holds the three languages. `contact_rules.py` holds the validation limits. `build_site.py` writes static HTML into `public/`. The uploaded site is that folder. InfinityFree does not need PHP or a database.

The language switch is a relative link to the same filename in another language folder. It does not depend on JavaScript, and it does not reset the visitor to the home page.

## Decisions

1. Separate HTML files instead of a JavaScript dictionary. The page works without a script, the `lang` attribute is real, and InfinityFree only has to serve files. The cost is more files, so a generator keeps the three languages in step.

2. The form opens a mail program instead of posting to a script. Nothing personal is stored on the host. The cost is that a valid send needs a mail app. The email address is also a normal link, and a `noscript` note points to it.

3. System fonts instead of a downloaded font. The page does not call Google Fonts, so a font request cannot fail and does not add a third party. The cost is that the exact letterforms depend on the visitor’s computer.

No CSS framework and no icon pack are reused. There is nothing to license beyond the original files.
