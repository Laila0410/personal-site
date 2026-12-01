# AI evidence

Tool: Cursor, model Grok 4.7. Dates: 1 December 2026. Each block is a real exchange from this assignment. Evaluation sits under the exchange.

## 1. Planning

Prompt, from Laila, with the lesson PDF attached:

> /Users/laila/Downloads/Lesson 14 - Software Engineering - TSIS 01.pdf помоги, что нужно делать?

Response, in summary form that matches the reply she received: the task is an individual personal website plus an engineering record, due 6 December 2026, 23:59, with no resubmission. The site needs Kazakh, Russian, and English, desktop and mobile, InfinityFree HTTPS, and no purchased host. Required sections are the introduction, KBTU and the previous school, subjects, hobbies and achievements, projects, plans, contact, and a privacy note. Grades, phone, home address, and documents stay off the site. The eight assessed tasks are requirements, ethics, design, vibe-coded implementation, three languages, testing, the AI record, and launch. The submission files are 01_Report.pdf, the repository, 03_AI_Evidence.pdf, 04_Demo.txt, and 05_presentation.pptx.

Evaluation: the reply was used as the checklist. It did not invent biography. It correctly kept hosting and the second-person test as later steps.

## 2. Content baseline

Prompt:

> @/Users/laila/Downloads/TaubayLaila_TSIS.docx не знаю что еще добавить

Response: the CV already covered the introduction, experience, projects, skills, and links. Still required: the school before university, completed subjects, and future plans, plus a short home paragraph. The GPA 3.03 must not go on the public site. The typo “studetn” was flagged.

Evaluation: this stopped a grade from being published. The three gaps were real and were filled by the next messages.

## 3. Requirements update

Prompt, facts supplied by Laila: Almaty, Information Systems, third year, KBTU, SITE, 2024–2028, group 24BD. Subjects: Databases, Algorithms and Data Structures, Statistics, Web Development, Discrete Structures, Calculus II. Master’s interest not chosen, between ML Engineering and AI Engineering. If working, EdTech. AlfaCenter and Umay both 10.06.2026–10.07.2026. Elbasy medal described as the El Úmiti distinction. ICPC described as the international collegiate contest. Her CV already said the medal is silver and the ICPC diploma is first degree.

Response: home, education, plans, internship, and achievement paragraphs in Russian, with English and Kazakh drafts marked for her to read. The same dates were kept for both internships instead of being rewritten.

Evaluation: the text was adopted as the site copy. The shared internship month was not “corrected” into two different months.

## 4. Scope check, then the school facts

Prompt:

> школа это типа не студенчиский а школьный?

Response: yes. The brief wants the school before KBTU. SITE is the faculty and was already in the university line.

Next prompt:

> Школа-гимназия №25 - Шымкент 2018-2024. В Шымкенте имя Фаризы Онгарсыновой носит Общеобразовательная средняя школа № 28 2014-2018

Response: the education block, after checking the public name of gymnasium No. 25. The patronymic T. Ryskulov was added because that is the school’s official name, and she was asked to remove it if she did not want it. The street and the map link were left out.

Evaluation: the official name was a check, not a new school. She did not object. It is on the site.

## 5. Implementation, testing, debugging, refactor

Prompt:

> теперь сделай все что говорится в тсис, так чтобы я получила фуллку

What was done: a static generator, three languages, five pages, tests, and this report. The first test run failed three times.

Debug 1. `validate("Li", "l@kbtu.kz", "hello!!!!")` expected success. “hello!!!!” is 9 characters and the rule is 10. The rule stayed. The test sample was changed to 10 characters, and the 9-character case is now an expected failure.

Debug 2. The title test required the Latin name “Laila Taubay” on the Kazakh and Russian home pages. Those titles are “Лайла Таубай”, which is the right `title` for those languages. The test was changed. The pages were not renamed into English.

Debug 3. A banned-word scan found “password” inside the sentence “Do not send passwords or documents.” That sentence is a warning, not a leaked secret. The scan now looks for the student ID, a GPA, and a private-key marker. The warning stayed.

Refactor: home and projects both built the same project card. That markup moved into `project_card` in `build_site.py`.

Evaluation: the three failures were test mistakes or an over-broad scan, checked against the code before anything user-facing was weakened.

## 6. Agentic review

Prompt given to a second agent on 1 December 2026: review `/Users/laila/Documents/Ass3/tsis01` without editing. Read the generator, the copy, the CSS, the contact script, and the tests. Check the biography constraints, the missing games URL, and the ban on grades, phone, address, and student ID. Return concrete findings on requirements, security, accessibility, and maintainability.

Response: the second agent reported that the languages, facts, and privacy limits hold, then listed eight findings. Form errors were not tied to fields. Site/Source links did not name the project. A mailto URL can sit in history, and the button does nothing without JavaScript. The 404 page lacked a skip link and a content security policy. The email pattern was duplicated. Tests did not lock the internship dates or the empty games link. The privacy copy said the links were below. `font-weight: 650` is invalid. It also suggested dropping achievement sentences it could not re-source.

Evaluation and what changed: findings 1, 2, 4, 5, 6, 7, and the font weight were accepted and are in the code. The POST-method part of finding 3 was corrected: there is no server, so the form does not POST; a temporary mailto link is used instead, with a noscript note. Deleting the Elbasy and ICPC lines was rejected because those facts are Laila’s. Detail is in `docs/review.md`. After the edits, the 17 tests passed again.
