THE LEARNING PITCH — XP PROGRESSION UPDATE

This package updates the XP economy while preserving the existing Adventure World design, background image, music, course content, and interactions.

XP rules:
- 25 XP for each distinct unit completed.
- Level 1 to Level 2: 300 XP.
- Each subsequent level requires 25 XP more than the previous level (325, 350, 375, ...).
- XP is permanent once earned for a unit. Unchecking and rechecking a unit does not award XP again.
- Existing coin rewards remain 75 coins per distinct unit. Coins and XP are separate.
- Existing previously rewarded units are migrated into the XP ledger once, preserving earned rewards.

XP is stored locally in the browser under the key the-learning-pitch-xp-ledger-v1. It does not sync between devices. The factory reset feature clears this key because it uses the project namespace.

To test: extract the ZIP and open index.html in Firefox. Complete one new unit and verify that the level display increases by 25 XP. Reload the page and verify persistence. Uncheck and recheck that unit: no additional XP should be awarded.
