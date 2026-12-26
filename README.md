# Car Game

A party game for four friends in a car on the way to go skiing. One phone, passed between the passengers. The driver plays by voice only and never touches it. In English and French.

`index.html` is the whole game in one file, so any static host can serve it, including GitHub Pages.

## Change the cards

1. Edit `src/content.js` (English) and `src/content.fr.js` (French). Keep both lists in the same order, card for card. The general knowledge cards are in `src/content.culture.js` and the 18+ cards in `src/content.hot.js`, both languages in one file.
2. Run `python3 build.py` to rebuild `index.html`.

Rules and button texts are in `src/index.src.html`. The Barlow fonts are under the SIL Open Font License, in `src/fonts/LICENSE`.
