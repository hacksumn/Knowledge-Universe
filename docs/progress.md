# Learning Edition — v0.2

The original release exposed concept summaries but did not provide a learning curriculum. This release adds a full learning interface and materially broadens the library.

## Delivered

- 18 four-lesson foundation paths, 72 written lessons, 121 connected graph concepts.
- Twelve additional fields beyond the original six: math, physics, chemistry, biology, astronomy, Earth/climate science, history, philosophy, psychology, economics, programming, and cybersecurity.
- Written teaching, objectives, worked examples, exercises, feedback checkpoints, notes, sequential navigation, course progress, and resumption.
- Search across course descriptions and lesson teaching; category filters.
- Library appears on launch; graph inspector opens a related course lesson.
- Local persistence with corrupted-storage recovery and a visible session-only fallback.
- Usable learning content without WebGL; responsive desktop and mobile layouts; native dialog focus containment and Escape navigation.
- Free external reference resources. Most URLs were reachable in the environment; the LBNL and CISA sites returned HTTP 403 to automated requests, so accessibility of those two resources could not be confirmed here. Each is a known official resource; cybersecurity also links to accessible OWASP material.

## Validation

`npm test`: graph connectivity and coverage, unique concepts, 72 complete lesson records, valid checkpoint answers, every graph domain mapped to a lesson, search, safe progress parsing, completion gating, and persistence round trips.

`npm run test:browser`: actual headless Chromium checks of library navigation, taught content, incorrect and correct answers, completion, note/progress reload, lesson navigation, graph-to-curriculum access, mobile search/layout, empty results, and WebGL/storage fallback. Browser checks record uncaught errors on the main learning flow.

`npm run build`: TypeScript and production build.

## Boundaries

These are introductory foundation paths rather than exhaustive degrees. Notes and progress are browser/device-local. The graph's curated relationships are educational connections, not source-verified claims. External references are linked, not copied, and are not claims of endorsement. No AI provider, paid API, graph persistence backend, or cross-device account sync is introduced. GPU FPS targets remain unmeasured on the user's hardware.
