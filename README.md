# Knowledge Universe — Learning Edition

A free learning library connected to an interactive 3D knowledge graph.

**Live app:** https://hacksumn.github.io/Knowledge-Universe/

## Learn, then explore

The app now starts in the **Learning library**, with **18 fields, 72 written introductory lessons, and 121 graph concepts**. The original six technical fields are joined by mathematics, physics, chemistry, biology, astronomy, Earth and climate science, history, philosophy, psychology, economics, programming, and cybersecurity.

Each field has a four-lesson foundation path. Each lesson includes a learning objective, two teaching sections, a worked example, an exercise, a multiple-choice checkpoint with an explanation, personal notes, and free reference resources for deeper study. Lessons are original introductory material; linked books and courses are external resources and are not reproduced or presented as endorsements. These are foundation paths, not exhaustive or accredited curricula.

- Search across fields and lesson content; browse science, technology, and society categories.
- Answer the checkpoint correctly to mark a lesson complete.
- Resume a recent lesson, review completed material, or move to the next lesson.
- Notes and progress persist in this browser on this device. There is **no cross-device sync or account backend**. If storage is unavailable, the app explains that changes last only for the session.
- Select **Explore universe** to use the graph. Select a concept and **Open curriculum** to enter a related lesson in its field. The lesson may cover the broader topic rather than every detail of the selected graph label.
- Course lessons remain available if WebGL is unavailable; only the graph requires WebGL 2.

No paid AI requests, API credentials, or paid backend are used. The library is a finite authored collection; it does not generate arbitrary new subjects on demand. Free references extend study beyond the built-in lessons.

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

Browser tests use an installed Chromium. Set `CHROMIUM_PATH` to a different executable if needed. The test runner starts and stops Vite automatically. To test an already deployed version, set `TEST_BASE_URL` to its full URL including trailing slash. Browser tests use isolated storage and do not change the published curriculum.

## Graph controls

Left drag orbits, right drag pans, and scroll zooms. Click a sphere to select and focus it; double-click or F focuses again. Shift-drag pins a sphere for the session. `/` searches; Home restores the overview; Escape deselects or closes dialogs. Panels collapse independently and immersive view hides both. Preferences control labels and camera motion; reduced motion follows system preferences on launch. Graph positions and pins reset on reload.

## Hosting and future updates

GitHub Pages serves the root of the `gh-pages` branch. Source stays on `main`. Relative asset paths support the repository URL prefix.

To update the live app: run tests and build, then replace the published files on `gh-pages` with the contents of `dist/` plus an empty `.nojekyll`. Updating `main` alone does not publish a build. Keep generated assets out of `main` and retain the existing deployment branch history.

Later work can add deeper course sequences, more fields, source-specific graph references, optional provider-backed tutoring, and synchronized progress. Credentials must remain server-side if AI services are introduced.
