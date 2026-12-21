# Agent notes

- The desk view (`desk.js`, `style.css`) draws every object at one real-world scale: an A4 page is 360 px (about 1.71 px/mm). Size a prop from the object's measured extent inside its image (alpha bounds per horizontal band), not the image width: padding, cables and spoons inflate it.
- Objects visitors should notice belong inside `home()`'s opening frame. Check their on-screen rectangle at 1280×720, 1366×768, 1440×900, 1920×1080 and 1024×768; phones and iPad portrait open on the intro card instead, so check those too.
- Desk photos are AI-generated true 90° overhead shots on a transparent background; side-view objects (a desk lamp) never read correctly from above. Record provenance in `assets/desk/README.md`.
- GitHub Pages caches `style.css` and `desk.js` for 10 minutes: after a deploy, fetch them with `cache: 'reload'` before judging the live site.
