"""Course catalog — the relational mirror of the portal course export (Spec 1).

`gen-ai-course-data/*.json` is the production export: course → topics → units → contents, plus
`exam_sections` on ASSESSMENT units. This package imports it into ten relational tables so the
hierarchy, its production ordering, and every source artifact (reading material, transcript, slides)
are queryable by portal UUID — none of which the flat `("content", course, session)` memory store
could express.

Layer A (here) is the catalog. Layer B is the existing LangGraph store, which `importer` keeps
writing so `assemble`/`get_source`/`list_sessions` and the frontend work unchanged.

Nothing in this package embeds anything: no catalog row has a `store.search(query=...)` caller, so
every write is `index=False`. Text is stored, making a later backfill a one-command job.
"""
