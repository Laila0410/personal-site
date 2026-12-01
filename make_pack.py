"""Build the report PDF, the AI-evidence PDF, and the slides."""

import html
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
OUT = ROOT / "submission"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def inline(text):
    escaped = html.escape(text)
    parts = []
    while "`" in escaped:
        before, _, rest = escaped.partition("`")
        code, _, escaped = rest.partition("`")
        parts.append(before + "<code>" + code + "</code>")
    parts.append(escaped)
    return "".join(parts)


def md_to_html(text):
    lines = text.splitlines()
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            buff = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buff.append(html.escape(lines[i]))
                i += 1
            out.append("<pre>" + "\n".join(buff) + "</pre>")
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            cells = [[inline(c.strip()) for c in row.strip("|").split("|")] for row in rows]
            body = ["<table>"]
            for index, row in enumerate(cells):
                if index == 1 and set("".join(row).replace("-", "")) == set():
                    continue
                tag = "th" if index == 0 else "td"
                body.append("<tr>" + "".join(f"<{tag}>{cell}</{tag}>" for cell in row) + "</tr>")
            body.append("</table>")
            out.append("".join(body))
            continue
        if line.startswith("### "):
            out.append(f"<h3>{inline(line[4:])}</h3>")
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("# "):
            out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("> "):
            out.append(f"<blockquote><p>{inline(line[2:])}</p></blockquote>")
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif line.strip() == "":
            pass
        else:
            out.append(f"<p>{inline(line)}</p>")
        i += 1
    return "\n".join(out)


STYLE = """
@page { margin: 16mm 14mm; }
body { font-family: "Arial Unicode MS", "Arial Unicode", Arial, sans-serif; color: #1c1915; line-height: 1.45; font-size: 11pt; }
h1 { font-size: 20pt; margin: 1.2em 0 0.3em; page-break-after: avoid; }
h2 { font-size: 14pt; margin: 1em 0 0.3em; page-break-after: avoid; }
h3 { font-size: 12pt; margin: 0.8em 0 0.2em; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 0.5em 0 1em; page-break-inside: avoid; }
th, td { border: 1px solid #cfc6b6; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #17241e; color: #f6f1e7; }
code, pre { font-family: "SF Mono", Menlo, monospace; font-size: 9pt; }
pre { white-space: pre-wrap; background: #f6f1e7; padding: 8px; }
blockquote { margin-left: 0; border-left: 3px solid #1b4332; padding-left: 10px; }
.cover { page-break-after: always; min-height: 70vh; }
.cover h1 { font-size: 28pt; }
.muted { color: #5e584e; }
"""


def page(title, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>{STYLE}</style>
</head>
<body>
{body}
</body>
</html>
"""


def report_body():
    sections = [
        DOCS / "requirements.md",
        DOCS / "ethics.md",
        DOCS / "design.md",
        DOCS / "diagrams" / "sequence-contact.mmd",
        DOCS / "diagrams" / "components.mmd",
        DOCS / "traceability.md",
        DOCS / "review.md",
        DOCS / "reflection.md",
    ]
    parts = ["""<section class="cover">
<p class="muted">Software Engineering · Teacher-Supervised Individual Study 01</p>
<h1>Vibe-coded personal website</h1>
<p>Taubay Laila Assylkhakyzy<br>24B032051<br>Kazakh-British Technical University<br>1 December 2026</p>
<p>Files in this package: this report, the repository, the AI evidence, 04_Demo.txt, and 05_presentation.pptx.</p>
</section>"""]
    for path in sections:
        if path.suffix == ".mmd":
            parts.append(f"<h2>Diagram source: {html.escape(path.name)}</h2><pre>{html.escape(path.read_text(encoding='utf-8'))}</pre>")
        elif path.name == "reflection.md":
            words = len(path.read_text(encoding="utf-8").split())
            parts.append(f"<h1>T8. Reflection</h1><p class=\"muted\">{words} words.</p>")
            parts.append(md_to_html(path.read_text(encoding="utf-8")))
        else:
            parts.append(md_to_html(path.read_text(encoding="utf-8")))
    desktop = (DOCS / "wireframes" / "home-desktop.svg").read_text(encoding="utf-8")
    mobile = (DOCS / "wireframes" / "home-mobile.svg").read_text(encoding="utf-8")
    parts.append("<h2>Wireframes</h2><h3>Desktop home</h3>" + desktop)
    parts.append("<h3>Mobile home</h3>" + mobile)
    parts.append("<h2>Launch</h2><p>The release folder is <code>public/</code>. It is not on InfinityFree yet. 04_Demo.txt records that limit. Free SSL is turned on in the InfinityFree panel after upload. No host and no domain were purchased.</p>")
    return "\n".join(parts)


def print_pdf(html_path, pdf_path):
    html_path.write_text(page(html_path.stem, html_path.read_text(encoding="utf-8") if False else ""), encoding="utf-8")


def chrome_pdf(html_path, pdf_path):
    uri = html_path.resolve().as_uri()
    subprocess.run(
        [CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", uri],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def write_slides():
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.util import Inches, Pt

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    ink = RGBColor(0x1C, 0x19, 0x15)
    cream = RGBColor(0xF6, 0xF1, 0xE7)
    green = RGBColor(0x1B, 0x43, 0x32)

    slides = [
        ("Personal website", ["Taubay Laila · 24B032051", "Software Engineering, TSIS 01", "Kazakh, Russian, and English", "1 December 2026"]),
        ("What was built", ["Five pages: home, education, projects, activities, contact", "Static files generated from one content source", "Ready to upload to a free InfinityFree subdomain", "No login, no stored messages, no published grades"]),
        ("How the scope changed", ["Iteration 1: CV note. GPA removed from the public scope.", "Missing: school, subjects, plan, internship dates.", "Iteration 2: both Shymkent schools, six subjects, dates, master’s plan.", "Master’s field is still open: ML Engineering or AI Engineering."]),
        ("Privacy", ["Public: study, projects, professional links, university email.", "Omitted: GPA, student ID, phone, home address, documents.", "Contact form checks fields, then opens the mail app.", "InfinityFree password is not in the repository."]),
        ("Design choices", ["One HTML file per language, so the switch is a link.", "Visitor stays on the same page after changing language.", "System fonts. No CSS framework and no remote font.", "Trade-off: more files, kept in step by the generator."]),
        ("What a visitor can do", ["Read KBTU, SITE, Information Systems, 2024–2028.", "See Gymnasium No. 25 and School No. 28.", "Open MathWay and Chess AI Trainer.", "Python Games has no invented link."]),
        ("Tests", ["17 automated tests, all passing.", "Navigation, three languages, dates, form rules, privacy.", "Browser: door, English home, Russian home, contact form.", "Narrow width: the header wraps."]),
        ("Review", ["Accepted: field errors, named links, font weight, 404 page.", "Corrected: do not POST the form. There is no server.", "Rejected: do not delete the Elbasy medal or the ICPC diploma.", "Those two facts come from my own notes."]),
        ("What was hard", ["The CV was not enough for the brief.", "Both internships were given the same dates. They stayed that way.", "Kazakh was drafted with an assistant and still needs my read.", "A live URL cannot be invented."]),
        ("Still to do before the deadline", ["Create the free InfinityFree subdomain and upload public/.", "Turn on free SSL and write the https URL in 04_Demo.txt.", "Read the Kazakh pages.", "Ask one person to click through and fill docs/manual-test.md."]),
    ]
    for title, bullets in slides:
        layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(layout)
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = cream
        bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.28), Inches(7.5))
        bar.fill.solid()
        bar.fill.fore_color.rgb = green
        bar.line.fill.background()
        box = slide.shapes.add_textbox(Inches(0.7), Inches(0.45), Inches(12), Inches(1.2))
        p = box.text_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = ink
        p.font.name = "Georgia"
        body = slide.shapes.add_textbox(Inches(0.7), Inches(2.0), Inches(11.5), Inches(4.8))
        frame = body.text_frame
        frame.word_wrap = True
        for index, bullet in enumerate(bullets):
            para = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
            para.text = bullet
            para.font.size = Pt(24)
            para.font.color.rgb = ink
            para.font.name = "Calibri"
            para.space_after = Pt(14)
    prs.save(OUT / "05_presentation.pptx")


def main():
    OUT.mkdir(exist_ok=True)
    report_html = OUT / "report.html"
    report_html.write_text(page("TSIS 01 report", report_body()), encoding="utf-8")
    evidence_html = OUT / "evidence.html"
    evidence = md_to_html((DOCS / "ai-evidence.md").read_text(encoding="utf-8"))
    evidence_html.write_text(page("AI evidence", "<section class='cover'><h1>AI evidence</h1><p>Taubay Laila · 24B032051 · 1 December 2026</p></section>" + evidence), encoding="utf-8")
    chrome_pdf(report_html, OUT / "01_Report.pdf")
    chrome_pdf(evidence_html, OUT / "03_AI_Evidence.pdf")
    write_slides()
    print("packed")


if __name__ == "__main__":
    main()
