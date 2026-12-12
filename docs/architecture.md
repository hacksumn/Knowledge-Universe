# Architecture

React 19 and TypeScript provide the interface. Vite builds a static application for GitHub Pages. No server or API credentials are required.

- `curriculum.ts`: typed courses, 72 original lesson records, references, content search, and matching concepts to related lessons.
- `Academy.tsx`: native-dialog learning library, course navigation, lesson reader, feedback checkpoints, notes, progress, and resumption. First screen on launch.
- `progress.ts`: versioned local-storage parsing and validation; safe completion rules. Invalid IDs, corrupt JSON and unknown versions are discarded. Storage-denied mode keeps state for the current session and displays the limitation.
- `data.ts`: original concepts plus course-derived concepts for new fields; deterministic positions and typed relationships. Graph links accept both string endpoints and force-graph-resolved objects.
- `main.tsx`: graph renderer, camera/search controls, inspector, and library entry points. A local error boundary isolates graph errors so learning can remain available.
- `store.ts`: Zustand graph UI state. Simulation does not trigger React updates on each tick.
- `styles.css`, `learning.css`: graph and learning interface styling.

Progress contains completed lesson IDs, note text keyed by ID, and the last lesson. It is saved on this browser/device only. It does not sync through GitHub or an account. Lesson hash links can reopen a particular lesson on reload. Checkpoint correctness gates completion, but lessons are freely browsable without prerequisites being locked.

Vitest validates pure data and state rules; Playwright tests the real interface using Chromium. Production files are committed separately to `gh-pages`; source and tests stay on `main`.

Future server-backed features should preserve the separation between curriculum/graph data, rendering, and provider reasoning. API secrets must remain server-side, never in graph exports or a VITE_ environment variable.
