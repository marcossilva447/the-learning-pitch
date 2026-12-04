# The Learning Pitch — Factory Reset Update

This update preserves the current platform and adds a more comprehensive factory reset.

## Restore factory settings
The discreet footer control is now labelled **Restore factory settings**. It uses a two-step confirmation, including typing `RESET`, before proceeding.

It removes locally stored Learning Pitch data from this browser:
- Unit completion and progress.
- Contextual notes and saved study responses.
- Study Timer settings and state.
- Learning Hub title, description, category and URL customizations.
- Drag-and-drop grid/card arrangements.
- Other Learning Pitch-owned local preferences.

The reset checks the platform's storage namespaces (`the-learning-pitch-*` and `tlp-*`) across localStorage and sessionStorage. It also removes namespaced IndexedDB databases and Cache Storage entries, if any exist, and service workers scoped to this project path, if any are registered. It does not clear unrelated browser storage or modify the GitHub repository.

After reset, the page reloads with original site content and default arrangement. This affects only the current browser/device. It cannot erase customizations saved in another browser/device.

## Install
Extract the ZIP, test `index.html` locally, then upload/replace the four HTML files and `assets/` folder in GitHub while preserving folder structure. No server or external service is required.
