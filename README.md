# The Learning Pitch — Offline Edition

This ZIP contains a static, offline-friendly version of the platform.

## Files
- `index.html` — styled home page with three large, clickable navigation cards to the study phases.
- `course-foundations.html` — recommended first phase.
- `course-intermediate.html` — recommended second phase.
- `course-consolidation.html` — recommended third phase.
- `assets/index.css` — external copy of the home page CSS.
- `assets/course.css` — external copy of the course-page CSS.

## Open offline
Extract the ZIP and double-click `index.html`. Use the links on the page to open each study phase. No server, internet connection, profile storage, or JavaScript interaction is required.

You can also open any `course-*.html` file directly from the file manager.

## About the study sequence
The 145 unit titles and their original unit numbers are retained from the B1–B2 edition of *English Grammar in Use*. The three-phase sequence is a pedagogical recommendation:
1. Foundations — sentence tense reference, questions, nouns and reference.
2. Intermediate — aspect, future forms, modals, description and prepositions.
3. Consolidation — conditionals, passive, reported speech, verb patterns, relative clauses, conjunctions and phrasal verbs.

All units are listed on the corresponding phase page. The sequence does not lock content or prevent revisiting earlier topics.

## CSS
The original inline `<style>` blocks remain in each HTML page. The matching CSS is also provided as separate files in `assets/` for future development. The external CSS files are not required for the pages to render.

## Future development
This edition intentionally does not implement profile creation, local progress tracking, drag-and-drop priority ranking, or navigation logic in JavaScript. The pages are static so you can later add your own scripts and external actions without depending on the prototype's previous JavaScript.
