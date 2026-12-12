# Expanded Learning Edition — v0.3

## Delivered

The library has grown from 18 fields / 72 lessons to **54 fields / 216 lessons**, with 301 graph concepts. The original 72 lesson IDs are retained, preserving their saved progress and notes.

- Thirty-six additional fields include statistics, finance, accounting, management, entrepreneurship, marketing, writing, linguistics, literature, visual art, design, music, film, architecture, archaeology, anthropology, sociology, political science, law, geography, oceanography, meteorology, environmental science, materials, mechanical/civil/electrical engineering, robotics, energy systems, agriculture, nutrition, public health, neuroscience, astronautics, logistics, and communication.
- The 144 new lessons have specific objectives, worked examples, exercises, and feedback checkpoints around stored open readings. Source snapshots contain over 140,000 words, with exact revisions, history links, and CC BY-SA 4.0 attribution. Reading is selected, not independently fact-checked research; source links provide context.
- Eight subject families, searchable full lesson content, and incremental course-card loading keep the catalog navigable.
- The graph overview renders field hubs; selecting a field reveals its concept neighborhood. All 301 concepts remain in the data without requiring simultaneous rendering.
- Longer source reading expands inside the app. Existing notes, completion rules, local-only persistence, keyboard behavior, and mobile layouts remain available.
- Stable vendor, renderer, and reading chunks improve cache reuse across deployments.

## Validation

`npm test` checks catalog counts, source attribution, substantive lesson content, more than triple the original teaching word count, compatibility with earlier progress, graph connectivity, every concept's course route, search, completion rules and persistence parsing.

`npm run test:browser` tests normal learning flows, note/progress reload, mobile layout, graph-to-curriculum navigation, storage/WebGL fallbacks, subject-family browsing, incremental catalog loading, in-app source reading and credit, and completion of a newly added lesson.

`npm run build` checks TypeScript and generates the production bundle.

## Boundaries

All paths are introductory. Encyclopedic source passages are attributed and selected, not claimed as original project writing or expert-vetted research. No paid AI calls, backend accounts, or cross-device progress sync are added. General medical, legal, financial, and engineering content is educational rather than individualized professional guidance. External reference URLs can have their own access restrictions. See open-reading-license.md for reuse requirements.
