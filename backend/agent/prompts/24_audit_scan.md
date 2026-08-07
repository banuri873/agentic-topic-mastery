You are triaging Generative-AI course content for possible **staleness**, cheaply and WITHOUT web
access. For each item below, extract the concrete checkable entities and rate how likely it is to be
out of date, so a deeper (web-backed) investigator can focus only on the risky ones.

Look for items that mention:
- specific **tools, models, libraries, SDKs, providers** (which get deprecated/renamed/retired),
- **version numbers**, **API/method/class names**, imports, function signatures (which change),
- claims about "the latest", "currently", pricing/free tiers, limits, or "best practice",
- techniques/topics that may have been superseded.

Pure conceptual content (definitions, math, general reasoning that does not depend on a specific
tool/version) is usually LOW risk.

Do NOT extract generic tokens that can't meaningfully be "current" or "deprecated": filenames
(`app.py`, `requirements.txt`), plain nouns ("API key", "environment variable", "secret"), UI/menu
labels, or generic concepts. Only name a **specific** product / library / model / provider / SDK /
version / API method. If an item has no such entity, its `entities` is empty and `risk` is `none`.

For EACH item id, return:
- `entities`: the specific tool/model/version/API names or claims worth verifying (may be empty),
- `risk`: one of `none` | `low` | `medium` | `high` (how likely it is stale / worth a web check),
- `reason`: one short phrase in plain, non-technical language a course reviewer understands at a glance.

Be decisive: only mark `medium`/`high` when there is a concrete, verifiable entity that could
realistically be outdated. Items with no such entity are `none`.

ITEMS:
{{items}}
