# The Learning Pitch — Study Streak Update

Adds a local Study Streak dashboard to the homepage and records access/activity days across all four pages.

## Metrics
- Current streak: consecutive local calendar dates with at least one platform visit.
- Best streak: longest consecutive access streak recorded in this browser.
- Access days: distinct dates on which the platform was opened.
- Study days: distinct dates on which a unit checkbox was changed.

The calendar shows the last 30 local dates. A day with access is shaded; a day with a unit checkbox change receives a stronger study-activity shade. Multiple visits or checkbox changes on the same date count only once.

## Storage and limitations
Data is stored locally in this browser using Learning Pitch localStorage keys. It is not synchronized across browsers/devices and may be lost if browser site data is cleared. The existing Restore factory settings action clears these new records too.

The streak measures platform access, not learning quality. Study activity is a simple proxy (a unit checkbox change), not a measure of time, mastery or depth.

## Install
Extract the ZIP, test `index.html` locally, then upload/replace the four HTML files and `assets/` folder in GitHub while preserving the folder structure.


Game rewards and settings:
- Each unique completed unit awards 75 coins (no duplicate reward if unchecked/rechecked).
- Each distinct access/streak day awards one star, once per calendar day.
- Settings include panel opacity, sound volume, and an original browser-generated chiptune loop. Music requires a user click and does not autoplay.
- Rewards/settings are stored locally in this browser and are cleared by Restore factory settings.
