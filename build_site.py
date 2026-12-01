"""Generate the static personal site into public/."""

import html
import shutil
from pathlib import Path

import contact_rules
import site_content as content

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
ASSETS = ROOT / "assets"


def esc(value):
    return html.escape(str(value), quote=True)


def page_href(page):
    return "index.html" if page == "home" else f"{page}.html"


def render_links(lang, links):
    ui = content.UI[lang]
    parts = []
    for kind, href, label in links:
        if href.startswith("mailto:"):
            parts.append(f'<a href="{esc(href)}">{esc(label)}</a>')
            continue
        hidden = f' <span class="visually-hidden">({esc(ui["new_tab"])})</span>'
        parts.append(
            f'<a href="{esc(href)}" target="_blank" rel="noopener noreferrer">{esc(label)}{hidden}</a>'
        )
    return parts


def project_links(lang, project):
    ui = content.UI[lang]
    items = []
    for kind, href in project["links"]:
        label = ui["open"] if kind == "site" else ui["source"]
        items.append((kind, href, f"{label}: {project['title']}"))
    return render_links(lang, items)


def shell(lang, page, body, prefix, script=False):
    ui = content.UI[lang]
    title = content.TITLES[lang][page]
    full_title = title if page == "home" else f"{title} · Laila Taubay"
    description = content.DESCRIPTIONS[lang][page]
    nav = []
    for key in content.PAGES:
        current = ' aria-current="page"' if key == page else ""
        nav.append(f'<li><a href="{esc(page_href(key))}"{current}>{esc(ui[key])}</a></li>')
    langs = []
    for code in content.LANGS:
        current = ' aria-current="true"' if code == lang else ""
        href = f"{prefix}{code}/{page_href(page)}"
        label = {"kk": "Қазақша", "ru": "Русский", "en": "English"}[code]
        langs.append(f'<li><a href="{esc(href)}" hreflang="{code}" lang="{code}"{current}>{label}</a></li>')
    script_tag = f'<script src="{prefix}js/contact.js"></script>' if script else ""
    return f"""<!DOCTYPE html>
<html lang="{content.HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; base-uri 'none'; form-action 'none'">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}css/site.css">
</head>
<body>
<a class="skip" href="#content">{esc(ui["skip"])}</a>
<header class="site-header">
<div class="header-inner">
<a class="brand" href="index.html">Laila Taubay</a>
<nav aria-label="{esc(ui["nav"])}"><ul>{"".join(nav)}</ul></nav>
<nav aria-label="{esc(ui["lang"])}"><ul class="lang-list">{"".join(langs)}</ul></nav>
</div>
</header>
<main id="content">
{body}
</main>
<footer class="site-footer">
<p>{esc(ui["footer"])}</p>
<p><a href="contact.html#privacy">{esc(ui["privacy"])}</a> · {esc(ui["updated"])}</p>
</footer>
{script_tag}
</body>
</html>
"""


def project_card(lang, project):
    links = project_links(lang, project)
    link_html = f'<p class="links">{"".join(links)}</p>' if links else ""
    return (
        f'<article class="project"><div class="project-top"><h3>{esc(project["title"])}</h3>'
        f'<p class="meta">{esc(project["meta"])}</p></div><p>{esc(project["text"])}</p>{link_html}</article>'
    )


def render_home(lang):
    data = content.HOME[lang]
    facts = []
    for heading, text in data["facts"]:
        facts.append(f"<article><h2>{esc(heading)}</h2><p>{esc(text)}</p></article>")
    cards = [project_card(lang, project) for project in content.PROJECTS[lang][:2]]
    return f"""<p class="kicker">{esc(data["kicker"])}</p>
<h1>Laila Taubay</h1>
<p class="lede">{esc(data["intro"])}</p>
<section class="facts">{"".join(facts)}</section>
<h2>{esc(data["work_title"])}</h2>
<div class="stack">{"".join(cards)}</div>
"""


def render_education(lang):
    data = content.EDU[lang]
    schools = "".join(f"<li>{esc(item)}</li>" for item in data["schools"])
    subjects = []
    for name, text in content.SUBJECTS[lang]:
        subjects.append(f"<article class=\"subject\"><h3>{esc(name)}</h3><p>{esc(text)}</p></article>")
    courses = "".join(f"<li>{esc(item)}</li>" for item in content.COURSES[lang])
    return f"""<p class="kicker">{esc(data["kicker"])}</p>
<h1>{esc(content.TITLES[lang]["education"])}</h1>
<h2>{esc(data["university_h"])}</h2>
<p>{esc(data["university"])}</p>
<h2>{esc(data["school_h"])}</h2>
<ul>{schools}</ul>
<h2>{esc(data["subjects_h"])}</h2>
<p class="muted">{esc(data["subjects_note"])}</p>
<div class="stack">{"".join(subjects)}</div>
<h2>{esc(data["courses_h"])}</h2>
<ul>{courses}</ul>
"""


def render_projects(lang):
    cards = [project_card(lang, project) for project in content.PROJECTS[lang]]
    skills = []
    for name, text in content.SKILLS[lang]:
        skills.append(f"<dt>{esc(name)}</dt><dd>{esc(text)}</dd>")
    ui = content.UI[lang]
    skills_h = ui["skills"]
    kicker = ui["work_kicker"]
    return f"""<p class="kicker">{esc(kicker)}</p>
<h1>{esc(content.TITLES[lang]["projects"])}</h1>
<div class="stack">{"".join(cards)}</div>
<h2>{esc(skills_h)}</h2>
<dl>{"".join(skills)}</dl>
"""


def render_activities(lang):
    data = content.ACT[lang]
    jobs = []
    for title, text in data["jobs"]:
        jobs.append(f"<article class=\"block\"><h3>{esc(title)}</h3><p>{esc(text)}</p></article>")
    achs = "".join(f"<li>{esc(item)}</li>" for item in data["achs"])
    extras = "".join(f"<li>{esc(item)}</li>" for item in data["extras"])
    youtube = render_links(lang, [("YouTube", "https://www.youtube.com/@LailaTaubay", "YouTube")])
    return f"""<p class="kicker">{esc(data["kicker"])}</p>
<h1>{esc(content.TITLES[lang]["activities"])}</h1>
<h2>{esc(data["exp_h"])}</h2>
<div class="stack">{"".join(jobs)}</div>
<h2>{esc(data["ach_h"])}</h2>
<ul>{achs}</ul>
<h2>{esc(data["extra_h"])}</h2>
<ul>{extras}</ul>
<p class="links">{youtube[0]}</p>
<h2>{esc(data["plans_h"])}</h2>
<p>{esc(data["plans"])}</p>
<h2>{esc(data["hobby_h"])}</h2>
<p>{esc(data["hobbies"])}</p>
"""


def render_contact(lang):
    data = content.CONTACT[lang]
    ui = content.UI[lang]
    privacy = "".join(f"<li>{esc(item)}</li>" for item in data["privacy"])
    links = "".join(f"<li>{item}</li>" for item in render_links(lang, content.LINKS))
    return f"""<p class="kicker">{esc(data["kicker"])}</p>
<h1>{esc(content.TITLES[lang]["contact"])}</h1>
<p class="lede">{esc(data["intro"])}</p>
<p>{esc(data["full_name"])}</p>
<ul class="plain-list">{links}</ul>
<h2>{esc(data["form_h"])}</h2>
<p class="form-note">{esc(data["form_note"])}</p>
<form id="contact-form" novalidate data-to="{esc(content.EMAIL)}" data-subject="{esc(ui["subject"])}" data-name-min="{contact_rules.NAME_MIN}" data-name-max="{contact_rules.NAME_MAX}" data-email-max="{contact_rules.EMAIL_MAX}" data-email-pattern="{esc(contact_rules.EMAIL_PATTERN)}" data-message-min="{contact_rules.MESSAGE_MIN}" data-message-max="{contact_rules.MESSAGE_MAX}" data-err-name="{esc(ui["err_name"])}" data-err-email="{esc(ui["err_email"])}" data-err-message="{esc(ui["err_message"])}">
<label for="name">{esc(ui["name"])}</label>
<input id="name" name="name" type="text" autocomplete="name" required minlength="{contact_rules.NAME_MIN}" maxlength="{contact_rules.NAME_MAX}" aria-describedby="name-error">
<p id="name-error" class="error" hidden></p>
<label for="email">{esc(ui["email"])}</label>
<input id="email" name="email" type="email" autocomplete="email" required maxlength="{contact_rules.EMAIL_MAX}" aria-describedby="email-error">
<p id="email-error" class="error" hidden></p>
<label for="message">{esc(ui["message"])}</label>
<textarea id="message" name="message" required minlength="{contact_rules.MESSAGE_MIN}" maxlength="{contact_rules.MESSAGE_MAX}" aria-describedby="message-error"></textarea>
<p id="message-error" class="error" hidden></p>
<p id="form-success" class="success" role="status" hidden>{esc(ui["success"])}</p>
<button type="submit">{esc(ui["send"])}</button>
</form>
<noscript><p>{esc(ui["noscript"])}</p></noscript>
<h2 id="privacy">{esc(data["privacy_h"])}</h2>
<ul>{privacy}</ul>
"""


RENDER = {
    "home": render_home,
    "education": render_education,
    "projects": render_projects,
    "activities": render_activities,
    "contact": render_contact,
}


def render_door():
    items = []
    for lang, href, label, note in content.DOOR["lines"]:
        items.append(
            f'<li><a href="{esc(href)}" hreflang="{lang}" lang="{lang}">{esc(label)} '
            f"<span>{esc(note)}</span></a></li>"
        )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(content.DOOR["title"])}</title>
<meta name="description" content="{esc(content.DOOR["description"])}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; base-uri 'none'; form-action 'none'">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<main id="content" class="door">
<p class="kicker">Kazakh · Russian · English</p>
<h1>{esc(content.DOOR["title"])}</h1>
<p class="lede" lang="kk">Тілді таңдаңыз.</p>
<p class="lede" lang="ru">Выберите язык.</p>
<p class="lede" lang="en">Choose a language.</p>
<ul class="door-list">{"".join(items)}</ul>
</main>
</body>
</html>
"""


def render_404():
    links = []
    for lang, href, label, _note in content.DOOR["lines"]:
        links.append(f'<li><a href="{esc(href)}" hreflang="{lang}" lang="{lang}">{esc(label)}</a></li>')
    text = []
    for lang in content.LANGS:
        ui = content.UI[lang]
        text.append(f'<p lang="{lang}">{esc(ui["not_found_text"])}</p>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · Laila Taubay</title>
<meta name="description" content="The requested page is not on this website.">
<meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; base-uri 'none'; form-action 'none'">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<main id="content">
<p class="kicker">404</p>
<h1>Page not found</h1>
{"".join(text)}
<ul class="door-list">{"".join(links)}</ul>
</main>
</body>
</html>
"""


def main():
    if PUBLIC.exists():
        shutil.rmtree(PUBLIC)
    (PUBLIC / "css").mkdir(parents=True)
    (PUBLIC / "js").mkdir()
    shutil.copy(ASSETS / "site.css", PUBLIC / "css" / "site.css")
    shutil.copy(ASSETS / "contact.js", PUBLIC / "js" / "contact.js")
    shutil.copy(ASSETS / "favicon.svg", PUBLIC / "favicon.svg")
    (PUBLIC / "index.html").write_text(render_door(), encoding="utf-8")
    (PUBLIC / "404.html").write_text(render_404(), encoding="utf-8")
    for lang in content.LANGS:
        folder = PUBLIC / lang
        folder.mkdir()
        for page in content.PAGES:
            html_text = shell(lang, page, RENDER[page](lang), "../", script=(page == "contact"))
            (folder / page_href(page)).write_text(html_text, encoding="utf-8")
    print(f"Wrote {PUBLIC}")


if __name__ == "__main__":
    main()
