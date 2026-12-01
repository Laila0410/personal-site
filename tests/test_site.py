"""Acceptance checks for the generated personal site."""

import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build_site  # noqa: E402
import contact_rules  # noqa: E402
import site_content as content  # noqa: E402

PUBLIC = ROOT / "public"
FORBIDDEN = ("3.03", "GPA", "24B032051", "lorem ipsum", "BEGIN PRIVATE KEY", "+7")


def setUpModule():
    build_site.main()


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.langs = []
        self.charsets = []
        self.titles = []
        self.descriptions = []
        self.h1 = 0
        self.hrefs = []
        self.external = []
        self.ids = []
        self.labels = []
        self.alts = []
        self.imgs = 0
        self.skip = False
        self.main = False
        self.current = None
        self.forms = []
        self.inputs = {}
        self._capture = None
        self._buf = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "html":
            self.langs.append(data.get("lang"))
        if tag == "meta" and data.get("charset"):
            self.charsets.append(data.get("charset").lower())
        if tag == "meta" and data.get("name") == "description":
            self.descriptions.append(data.get("content", ""))
        if tag == "a":
            href = data.get("href", "")
            self.hrefs.append(href)
            if href.startswith("http"):
                self.external.append(data)
            if href == "#content":
                self.skip = True
        if tag == "h1":
            self.h1 += 1
        if tag == "main" and data.get("id") == "content":
            self.main = True
        if tag == "img":
            self.imgs += 1
            self.alts.append(data.get("alt"))
        if "id" in data:
            self.ids.append(data["id"])
        if tag == "label" and data.get("for"):
            self.labels.append(data["for"])
        if tag == "form":
            self.forms.append(data)
        if tag in ("input", "textarea"):
            self.inputs[data.get("name")] = data
        if tag == "title":
            self._capture = "title"
            self._buf = []

    def handle_data(self, data):
        if self._capture:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if tag == "title" and self._capture == "title":
            self.titles.append("".join(self._buf).strip())
            self._capture = None


def parse(path):
    parser = Collector()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def pages():
    for lang in content.LANGS:
        for page in content.PAGES:
            name = "index.html" if page == "home" else f"{page}.html"
            yield lang, page, PUBLIC / lang / name


class SiteTests(unittest.TestCase):
    def test_pages_exist_for_three_languages(self):
        for _lang, _page, path in pages():
            self.assertTrue(path.is_file(), path)
        self.assertTrue((PUBLIC / "index.html").is_file())
        self.assertTrue((PUBLIC / "404.html").is_file())

    def test_language_charset_and_title(self):
        for lang, page, path in pages():
            doc = parse(path)
            self.assertEqual(doc.langs, [lang])
            self.assertIn("utf-8", doc.charsets)
            self.assertEqual(len(doc.titles), 1)
            if page == "home" and lang != "en":
                self.assertIn("Лайла Таубай", doc.titles[0])
            else:
                self.assertIn("Laila Taubay", doc.titles[0])
            self.assertTrue(doc.descriptions and doc.descriptions[0].strip())
            self.assertEqual(doc.h1, 1, path)

    def test_navigation_links_resolve(self):
        for lang, page, path in pages():
            doc = parse(path)
            for href in doc.hrefs:
                if href.startswith("#") or href.startswith("mailto:") or href.startswith("http"):
                    continue
                target = (path.parent / href.split("#")[0]).resolve()
                self.assertTrue(target.is_file(), f"{href} from {path}")

    def test_language_switch_keeps_the_same_page(self):
        for lang, page, path in pages():
            doc = parse(path)
            name = "index.html" if page == "home" else f"{page}.html"
            for code in content.LANGS:
                expected = f"../{code}/{name}"
                self.assertIn(expected, doc.hrefs, path)

    def test_education_facts_in_each_language(self):
        needles = {
            "kk": ["KBTU", "Information Systems", "Рысқұлов", "Оңғарсынова", "Databases", "Calculus II"],
            "ru": ["KBTU", "Information Systems", "Рыскулова", "Оңғарсыновой", "Databases", "Calculus II"],
            "en": ["KBTU", "Information Systems", "Ryskulov", "Ongarsynova", "Databases", "Calculus II"],
        }
        for lang, words in needles.items():
            text = (PUBLIC / lang / "education.html").read_text(encoding="utf-8")
            for word in words:
                self.assertIn(word, text)

    def test_home_intro_and_plans(self):
        for lang, word in (("kk", "магистратурада"), ("ru", "магистратуру"), ("en", "master")):
            home = (PUBLIC / lang / "index.html").read_text(encoding="utf-8")
            activity = (PUBLIC / lang / "activities.html").read_text(encoding="utf-8")
            self.assertIn("Laila Taubay", home)
            self.assertIn("EdTech", home)
            self.assertIn(word, home)
            self.assertIn("EdTech", activity)
            self.assertIn("ML Engineering", activity)
            self.assertIn("AlfaCenter", activity)
            self.assertIn("Umay", activity)
            if lang == "en":
                self.assertIn("10 June 2026", activity)
                self.assertIn("10 July 2026", activity)
            else:
                self.assertIn("10.06.2026", activity)
                self.assertIn("10.07.2026", activity)

    def test_projects_do_not_invent_a_games_link(self):
        for lang in content.LANGS:
            text = (PUBLIC / lang / "projects.html").read_text(encoding="utf-8")
            self.assertIn("https://math-way-peach.vercel.app", text)
            self.assertIn("https://chess-a-itrainer.vercel.app", text)
            self.assertIn("https://github.com/Laila0410/MathWay", text)
            self.assertIn("MathWay", text)
            games = text.split("Python Games", 1)[1].split("<h2>", 1)[0]
            self.assertNotIn("href=", games)

    def test_translations_are_not_copies(self):
        kk = (PUBLIC / "kk" / "index.html").read_text(encoding="utf-8")
        ru = (PUBLIC / "ru" / "index.html").read_text(encoding="utf-8")
        en = (PUBLIC / "en" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Мен Лайла", kk)
        self.assertIn("Я Лайла", ru)
        self.assertIn("I am Laila", en)
        self.assertNotEqual(kk, ru)

    def test_privacy_omits_grades_phone_and_student_id(self):
        for path in PUBLIC.rglob("*.html"):
            text = path.read_text(encoding="utf-8")
            for banned in FORBIDDEN:
                self.assertNotIn(banned, text, f"{banned} in {path}")
        privacy = (PUBLIC / "en" / "contact.html").read_text(encoding="utf-8")
        self.assertIn("student ID", privacy)
        self.assertIn("home address", privacy)

    def test_contact_form_and_validation_rules(self):
        self.assertEqual(contact_rules.validate("", "nope", "short"), ["name", "email", "message"])
        self.assertEqual(contact_rules.validate("Li", "l@kbtu.kz", "hello!!!!!"), [])
        self.assertIn("message", contact_rules.validate("Li", "l@kbtu.kz", "hello!!!!"))
        self.assertIn("message", contact_rules.validate("Li", "l@kbtu.kz", "x" * 1001))
        for lang in content.LANGS:
            doc = parse(PUBLIC / lang / "contact.html")
            self.assertIn("name", doc.labels)
            self.assertIn("email", doc.labels)
            self.assertIn("message", doc.labels)
            self.assertEqual(doc.forms[0]["data-name-min"], str(contact_rules.NAME_MIN))
            self.assertEqual(doc.forms[0]["data-message-min"], str(contact_rules.MESSAGE_MIN))
            self.assertEqual(doc.forms[0]["data-email-pattern"], contact_rules.EMAIL_PATTERN)
            page = (PUBLIC / lang / "contact.html").read_text(encoding="utf-8")
            self.assertIn("contact.js", page)
            self.assertIn('aria-describedby="name-error"', page)
            self.assertIn('aria-describedby="email-error"', page)
            self.assertIn('aria-describedby="message-error"', page)

    def test_other_pages_do_not_load_the_form_script(self):
        for lang, page, path in pages():
            if page == "contact":
                continue
            self.assertNotIn("contact.js", path.read_text(encoding="utf-8"))

    def test_external_links_are_marked(self):
        for lang, page, path in pages():
            doc = parse(path)
            for link in doc.external:
                self.assertEqual(link.get("target"), "_blank", path)
                self.assertIn("noopener", link.get("rel", ""))
                self.assertIn("noreferrer", link.get("rel", ""))

    def test_accessibility_landmarks(self):
        for lang, page, path in pages():
            doc = parse(path)
            self.assertTrue(doc.skip, path)
            self.assertTrue(doc.main, path)
            self.assertEqual(doc.imgs, len([alt for alt in doc.alts if alt is not None]))

    def test_responsive_and_reduced_motion_css(self):
        css = (PUBLIC / "css" / "site.css").read_text(encoding="utf-8")
        self.assertIn("@media (max-width: 700px)", css)
        self.assertIn("prefers-reduced-motion: reduce", css)
        self.assertIn(":focus-visible", css)

    def test_error_page_offers_three_languages(self):
        text = (PUBLIC / "404.html").read_text(encoding="utf-8")
        for lang in content.LANGS:
            self.assertIn(f"{lang}/index.html", text)
        self.assertIn('charset="utf-8"', text)
        self.assertIn('class="skip"', text)
        self.assertIn("Content-Security-Policy", text)
        door = (PUBLIC / "index.html").read_text(encoding="utf-8")
        self.assertIn('class="skip"', door)
        self.assertIn("Content-Security-Policy", door)

    def test_kazakh_and_cyrillic_characters(self):
        kk = (PUBLIC / "kk" / "education.html").read_text(encoding="utf-8")
        ru = (PUBLIC / "ru" / "education.html").read_text(encoding="utf-8")
        for char in "әғқңөұүі":
            self.assertIn(char, kk)
        self.assertIn("Шымкент", ru)
        self.assertIn("учёба".upper()[:1], ru)  # file is utf-8 and contains Cyrillic

    def test_parallel_content_counts(self):
        self.assertEqual(len(content.SUBJECTS["kk"]), 6)
        for lang in content.LANGS:
            self.assertEqual(len(content.PROJECTS[lang]), 3)
            self.assertEqual(len(content.SUBJECTS[lang]), len(content.SUBJECTS["en"]))
            self.assertEqual(len(content.UI[lang]), len(content.UI["en"]))


if __name__ == "__main__":
    unittest.main()
