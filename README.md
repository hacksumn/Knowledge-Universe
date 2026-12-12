# Knowledge Universe — Expanded Learning Edition

A free learning library connected to an interactive 3D knowledge graph.

**Live app:** https://hacksumn.github.io/Knowledge-Universe/

## Learn, then explore

The app now starts in the **Learning library**, with **54 fields, 216 lessons, and 301 graph concepts**. Eight subject families span natural sciences; mathematics and probability; computing and AI; engineering; people, history and society; arts and language; business and finance; and health, food and living systems.

Each field has a four-lesson foundation path. Each lesson includes a learning objective, two teaching sections, a worked example, an exercise, a multiple-choice checkpoint with an explanation, personal notes, and free reference resources for deeper study. The original 72 lessons remain in place. Another 144 lessons combine curated instructional prompts, worked examples, exercises and checkpoints with over 140,000 words of locally stored, attributed Wikipedia reading. Each imported lesson links its exact source revision, contributor history, and CC BY-SA 4.0 license. Longer reading can be expanded inside the lesson; it does not require leaving the app. Linked textbooks and courses remain additional external resources. These are foundation paths, not exhaustive or accredited curricula.

- Search across fields and lesson content; browse eight subject families. The catalog initially shows twelve course cards and loads more on request, while search covers the whole collection.
- Answer the checkpoint correctly to mark a lesson complete.
- Resume a recent lesson, review completed material, or move to the next lesson.
- Notes and progress persist in this browser on this device. There is **no cross-device sync or account backend**. If storage is unavailable, the app explains that changes last only for the session.
- Select **Explore universe** to use the graph. Its overview shows 54 subject hubs; selecting one reveals its concept neighborhood, so the entire 301-concept graph does not need to render at once. Select a concept and **Open curriculum** to enter a related lesson in its field. The lesson may cover the broader topic rather than every detail of the selected graph label.
- Course lessons remain available if WebGL is unavailable; only the graph requires WebGL 2.

No paid AI requests, API credentials, or paid backend are used. The library is a finite curated collection; it does not generate arbitrary new subjects on demand. Free references extend study beyond the built-in lessons.

## Run locally

Install Node.js 22 or newer:

```sh
npm ci
npm run dev
```

Vite prints the actual URL, normally http://localhost:5173. Dependencies require internet access to install. Fonts fall back to system fonts when Google Fonts is unavailable; reference resources open externally.

```sh
npm test             # graph integrity, curriculum coverage, search, checkpoint rules, persistence parsing
npm run build       # TypeScript + Vite production bundle
npm run preview     # production preview
npm run test:browser # Playwright interactions using /usr/bin/chromium by default
```

Browser tests use an installed Chromium. Set `CHROMIUM_PATH` to a different executable if needed. The test runner starts and stops Vite automatically. After building, set `TEST_PRODUCTION=1` to test the production bundle instead of the development server. To test an already deployed version, set `TEST_BASE_URL` to its full URL including trailing slash. Browser tests use isolated storage and do not change the published curriculum.

## Graph controls

Left drag orbits, right drag pans, and scroll zooms. Click a sphere to select and focus it; double-click or F focuses again. Shift-drag pins a sphere for the session. `/` searches; Home restores the overview; Escape deselects or closes dialogs. Panels collapse independently and immersive view hides both. Preferences control labels and camera motion; reduced motion follows system preferences on launch. Graph positions and pins reset on reload.

## Hosting and future updates

GitHub Pages serves the root of the `gh-pages` branch. Source stays on `main`. Relative asset paths support the repository URL prefix.

To update the live app: run tests and build, then replace the published files on `gh-pages` with the contents of `dist/` plus an empty `.nojekyll`. Updating `main` alone does not publish a build. Keep generated assets out of `main` and retain the existing deployment branch history.

Later work can add deeper course sequences, more fields, source-specific graph references, optional provider-backed tutoring, and synchronized progress. Credentials must remain server-side if AI services are introduced.

## Reading provenance and reuse

See [open-reading-license.md](docs/open-reading-license.md). The text snapshot is held in `apps/web/src/open-reading.json`; the lesson plans are in `expansion-plans.ts`. `scripts/import-open-reading.py` maintains provenance and rejects missing or ambiguous sources. Imported text and its adapted lessons are CC BY-SA 4.0, with attribution displayed in the reader. This does not relicense third-party software or reproduce linked OpenStax books.
