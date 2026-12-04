# The Learning Pitch — Full Learning Hub Edition

An offline-friendly, static English grammar learning platform.

## Structure
- `index.html` — home and phase navigation
- `course-foundations.html` — 33 original units + four Learning Hub field guides
- `course-intermediate.html` — 62 original units + five Learning Hub field guides
- `course-consolidation.html` — 50 original units + seven Learning Hub field guides
- `assets/` — retained external CSS copies

The original study sequence and all 145 unit titles are preserved. Each phase now includes curated external resources, authentic-language exploration, a production task and a precision checkpoint for each grammar domain. External resources require an internet connection.

Open `index.html` locally or publish the repository with GitHub Pages.

## Link curation

Grammar references use topic-specific pages where available. YouTube cards open either a verified individual video or a focused search for the exact grammar domain; search cards are explicitly labelled as searches, not as a single preselected video. External resources require an internet connection.

## Study progress

The three course pages include completion checkboxes for all 145 units. Progress is saved automatically with the browser's `localStorage` and is shared between the site's pages on the same browser and device. No account or server is required. Progress does not synchronize between devices or browsers and may be lost if the browser's site data is cleared. The home page shows the overall and phase totals; the reset control clears all saved completion marks on that browser.


## Personal contextual notes
Right-click anywhere on a course page and choose “Add a note here”. Notes are linked to the nearby content with a dynamic SVG connector. Drag the note to reposition it; the connector follows. Notes are stored in this browser using localStorage and are listed on the homepage under “My Notes”. They do not synchronize between browsers or devices.


## Personal contextual notes
Right-click anywhere on a course page and choose “Add a note here”. Notes are linked to the nearby content with a dynamic SVG connector. Drag the note to reposition it; the connector follows. Notes are stored in this browser using localStorage and are listed on the homepage under “My Notes”. They do not synchronize between browsers or devices.


## Floating Study Timer
A draggable timer is available on the homepage and all three course phases. It supports preset focus sessions (5–50 minutes), custom sessions (1–180 minutes), pause/resume/reset, and a five-minute break. Timer state is stored locally in the browser and uses a timestamp-based countdown so it remains accurate when the tab is inactive or the page is refreshed.


### Timer visibility fix
The timer styles are embedded directly in each HTML page (rather than only in the separate CSS assets), so the floating launcher and timer panel render on GitHub Pages and when opening the pages locally.
