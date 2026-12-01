# T1. Requirements baseline and Agile plan

## Audience, goals, scope

The visitor is a lecturer, a classmate, or an employer who wants a short, truthful picture of Laila Taubay. The goal is to show her study, projects, and plans without a login.

In scope: five pages (home, education, projects, activities, contact) in Kazakh, Russian, and English; desktop and mobile layout; a contact path that does not store messages.

Out of scope: authentication, a blog, extra languages, a paid domain, grades, a phone number, a home address, the student ID, and photographs of other people.

Constraints: original work, InfinityFree free subdomain, no purchased host, static files, UTF-8.

Risks: publishing the GPA from the CV; a broken or invented project link; Kazakh copy that was drafted with an assistant and not re-read; both internships carrying the same dates.

## Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The home page shows the name and a short introduction. |
| FR-02 | Every main page links to Home, Education, Projects, Activities, and Contact. |
| FR-03 | Education states KBTU, the major, the years, and the schools before university. |
| FR-04 | Education lists completed subjects with a one-line topic, not a grade. |
| FR-05 | Projects describes MathWay, Chess AI Trainer, and Python Games, and links a project only when a public URL exists. |
| FR-06 | Activities shows internships, achievements, extracurricular activities, interests, and future plans. |
| FR-07 | Every main page can switch among Kazakh, Russian, and English without leaving that page. |
| FR-08 | Contact shows a university email and a privacy statement. |
| FR-09 | The contact form checks required fields and does not store the message. |
| FR-10 | Public pages do not show a GPA, a phone number, a home address, or the student ID. |

## Non-functional requirements

| ID | Quality | Requirement |
|---|---|---|
| NFR-01 | Responsiveness | Layout reflows at a width of 700px. |
| NFR-02 | Usability | Navigation and language stay visible, and focus is visible. |
| NFR-03 | Accessibility | Correct `lang`, one `h1`, labels, skip link, and text alternatives where images exist. |
| NFR-04 | Privacy | Omitted personal data stays omitted. The privacy note says what is public. |
| NFR-05 | Security | No secrets in the repo, external links use `noopener`, the form has no backend. |
| NFR-06 | Performance | Static pages, no CSS framework, no remote font. |
| NFR-07 | Maintainability | Copy is separate from the template. README and AGENTS.md state the commands. |
| NFR-08 | Internationalisation | UTF-8, and Kazakh and Cyrillic characters survive the build. |

## User stories

US-01. As a visitor, I want a short introduction, so that I know whose site this is.
Given I open the English home page, when it loads, then I see “Laila Taubay” and a paragraph that mentions KBTU and Information Systems. AC-01.

US-02. As a visitor, I want to change language without losing my place.
Given I am on a main page, when I choose another language, then the same page opens in that language. AC-02.

US-03. As a lecturer, I want the school and the university on one page.
Given I open Education, when I read it, then I see KBTU, Information Systems, Gymnasium No. 25, and School No. 28. AC-03.

US-04. As a visitor, I want subject descriptions that are not grades.
Given I open Education, when I read the subject list, then each of the six subjects has a topic sentence and no GPA. AC-04.

US-05. As a visitor, I want project links only where a public site exists.
Given I open Projects, when I look at Python Games, then there is no link, while MathWay and Chess AI Trainer link to their public sites. AC-05.

US-06. As a visitor, I want an honest plan.
Given I open Activities, when I read the plan, then I see a master’s degree that is not chosen yet, the two fields ML Engineering and AI Engineering, and EdTech as the work interest. AC-06.

US-07. As a visitor, I want to write without creating an account.
Given I submit an empty contact form, when validation runs, then I see an error and nothing is stored. Given the fields are valid, when I submit, then my mail app opens. AC-07.

US-08. As a visitor on a phone, I want the same pages.
Given the viewport is under 700px, when I open a page, then the columns stack and the header wraps. AC-08.

## Backlog and iterations

Must: FR-01 through FR-10 and NFR-01 through NFR-08.
Should: a short motion treatment that turns off when reduced motion is requested; short courses on the education page.
Will not: login, extra languages, a custom domain, a CMS.

Iteration 1, 1 December 2026. Source: the CV note. Result: audience, scope, and exclusions. Change: the GPA was removed from the public scope. Gap: no school, no subjects, no plan, no internship dates.

Iteration 2, 1 December 2026. Source: the answers in this study. Result: schools, six subjects, dates, and the master’s / EdTech plan were added. The page set was locked at five pages and three languages.

Teacher checkpoints are not marked as approved here. The checkpoint log is the place to write the lecturer’s comment after each meeting. No comment has been invented.
