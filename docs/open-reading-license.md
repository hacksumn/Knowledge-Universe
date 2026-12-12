# Open reading: provenance and license

`apps/web/src/open-reading.json` contains selected English Wikipedia text passages by Wikipedia contributors. Each record identifies the article, full URL, exact revision URL, contributor-history URL, retrieval timestamp, license, and text-selection changes. No source images are imported.

This imported text and the adapted lessons constructed from it (including their instructional additions in `expansion-plans.ts`) are made available under the **Creative Commons Attribution–ShareAlike 4.0 International** license: https://creativecommons.org/licenses/by-sa/4.0/ . Reuse requires appropriate attribution, a license link, indication of changes, and compliance with share-alike requirements. Contributors can be consulted through the linked history and revision information. The app displays this attribution beside each imported lesson and retains it in the data.

Changes: introductory passages are selected; surrounding section headings and markup are omitted; learning objectives, examples, practice tasks, and feedback checkpoints are added separately. Original attributed passages are not represented as independently verified research or as writing authored by this project.

The eighteen pre-existing courses are original project lessons with external reference links. This notice does not relicense third-party software or imply that all repository code has the same license. Wikipedia and its contributors do not endorse this application. The imported readings are introductory reference material and may contain limitations or errors; the original revision is linked for context and verification.

## Updating readings

From the repository root run `python3 scripts/import-open-reading.py`. Existing snapshots are retained; use `--refresh` to fetch current revisions. The importer fails for missing pages, disambiguation pages, or insufficient substantive content instead of fabricating replacement text. Review revised readings and their checkpoints before publishing. Network requests keep TLS verification and use a bounded worker pool. Attribution metadata must be preserved when redistributing or adapting the text.
