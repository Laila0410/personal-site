# T7. Agentic review

Tool: Cursor agent, model Grok 4.7, 1 December 2026. The review read `build_site.py`, `site_content.py`, `contact_rules.py`, `assets/site.css`, `assets/contact.js`, and `tests/test_site.py`. It was asked not to edit files. The findings were then checked against the code.

## Accepted

1. Form errors were one combined paragraph. Each field now has its own error, `aria-invalid`, and `aria-describedby`. Focus moves to the first invalid field. Checked in the generated contact page and by the unit test.

2. “Site” and “Source” did not say which project they opened. The label is now “Site: MathWay” and the same pattern for Chess AI Trainer, in all three languages. The Codeforces link text is “Codeforces”.

3. `font-weight: 650` is not a real weight. It is now `600` on labels, terms, and form messages.

4. The privacy sentence said the links were below that section. They are above it. The three languages now say “above”.

5. The email pattern lived twice. The page now carries `data-email-pattern` from `contact_rules.EMAIL_PATTERN`, and the script reads that attribute. The test compares them.

6. The 404 page had no skip link and no content security policy. Both now match the other pages.

## Corrected

The review said to set `method="post"` on the form. That part is rejected as written and replaced. There is no server action. A POST would either hit the current page or, on a host that logs bodies, store the message this design is built to avoid. The form still uses `preventDefault`. A valid submission clicks a temporary `mailto` link instead of assigning `window.location`, so the message is not kept as the page address. A `noscript` note points at the mailbox.

## Rejected

The review suggested deleting achievement sentences it could not re-source inside the repository, including the Elbasy medal and the ICPC diploma. Those sentences stay. They come from Laila’s CV and from her own notes for this assignment: silver Elbasy medal, ICPC first-degree diploma, frontend and backend work at AlfaCenter, and functional testing at Umay. Removing them would hide required content. The dates and employer names were kept exactly as given.
