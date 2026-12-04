# The Learning Pitch — Learning Hub Editor + Full Reset

This update extends the consolidated four-page static site. It preserves the existing 145 units, phase structure, progress tracker, contextual notes and floating study timer.

## Local Learning Hub editing
Every resource card inside a Learning Hub now has:
- **Edit** — change category/label, title, description and URL.
- **Replace** — keep the card in place and enter a new title and URL; description and category can also be filled in.
- **Restore original** — restore that card's original curated content.

Changes are saved in this browser using localStorage. They do not change the GitHub files and do not sync to another browser/device. Original content remains embedded in the site and can be restored card by card.

## Discreet full platform reset
A small **Reset platform data** control appears below the footer on each page. After confirmation, it clears all `the-learning-pitch-*` local data: completed units, personal notes, timer settings and Learning Hub customizations. The page reloads with the original content.

## Install
Extract the ZIP and upload/replace the four HTML files and `assets/` folder in the GitHub repository, preserving the folder structure. Test locally first by opening `index.html`.

No server, database or external service is required.
