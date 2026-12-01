# T6. Traceability

Run on 1 December 2026: `python3 -m unittest tests.test_site -v` — 17 tests, all passed. Log: `results/unittest.txt`.

| Criterion | Check | Result |
|---|---|---|
| AC-01 home introduction | test_home_intro_and_plans, test_translations_are_not_copies | Pass |
| AC-02 language stays on the page | test_language_switch_keeps_the_same_page | Pass |
| AC-03 university and schools | test_education_facts_in_each_language | Pass |
| AC-04 six subjects, no GPA | test_education_facts_in_each_language, test_privacy_omits_grades_phone_and_student_id | Pass |
| AC-05 project links | test_projects_do_not_invent_a_games_link | Pass |
| AC-06 plans | test_home_intro_and_plans | Pass |
| AC-07 form validation | test_contact_form_and_validation_rules | Pass |
| AC-08 small screen | test_responsive_and_reduced_motion_css; browser at a narrow width | Pass |
| FR-02 navigation | test_navigation_links_resolve | Pass |
| FR-08 contact and privacy | test_contact_form_and_validation_rules, test_privacy_omits_grades_phone_and_student_id | Pass |
| FR-10 omitted data | test_privacy_omits_grades_phone_and_student_id | Pass |
| NFR-02 focus | test_responsive_and_reduced_motion_css (`:focus-visible`) | Pass |
| NFR-03 landmarks | test_accessibility_landmarks, test_language_charset_and_title | Pass |
| NFR-05 external links | test_external_links_are_marked | Pass |
| NFR-06 script only where needed | test_other_pages_do_not_load_the_form_script | Pass |
| NFR-08 UTF-8 and Kazakh | test_kazakh_and_cyrillic_characters, test_language_charset_and_title | Pass |
| Error page | test_error_page_offers_three_languages | Pass |
| Internship dates | test_home_intro_and_plans | Pass |

## Browser checks, 1 December 2026

| ID | Check | Result |
|---|---|---|
| M-01 | Language door to the English home page | Pass. Title “Laila Taubay”, introduction visible. |
| M-02 | English home to Russian home | Pass. URL changed from `/en/index.html` to `/ru/index.html`. |
| M-03 | Russian contact page | Pass. Name, email, and message have labels. |
| M-04 | Narrow width | Pass. Header links wrap under the name. |
| M-05 | Another person | Not done. See `docs/manual-test.md`. |

Contrast of the palette, computed from the CSS colors: body text 15.26:1, muted text 6.14:1, green links 9.65:1, header text 14.27:1, header secondary text 10.50:1. All are above the WCAG AA text threshold of 4.5:1.

## Security and dependability

The pages are static. HTTPS is a hosting setting, not a claim about a URL that is not live yet. The form does not post. External links use `noopener`. No password, token, or student ID is in the source. The release is the `public` folder, which can be rebuilt from the generator, so the source is the backup.
