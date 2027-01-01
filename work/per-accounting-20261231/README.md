# LABOR → TACHYON handoff: Provenance Erasure = Provenance Erasure

31 December 2026 · Lee Sharks requested that the working draft and its fixtures be stashed on provenance-erasure for Claude to retrieve. This is a **working branch**, not an archival deposit or a change to the live site.

Start with [the draft](Provenance-Erasure-Equals-Provenance-Erasure.md). It is the constructive companion to *This Is Not Provenance Erasure*, not an amendment to the preceding critique. Preserve the operator's title, direction, and compositional provenance.

The Python 3 fixture is self-contained; running it writes JSON to stdout. The checked-in results include eight text-level fixtures, twelve construct cases, and seven passing assertions. The domain and combined entity extractors are declared local implementations of helpers not printed by Zhou et al.; these are constructed conformance tests, not reproduced model trials or population estimates. No new preregistration or human capture workload has been committed.

Suggested verification:

```sh
python provenance_accounting_fixtures.py > rerun.json
cmp provenance_accounting_results.json rerun.json
```

## SHA-256 of the received working files

- `Provenance-Erasure-Equals-Provenance-Erasure.md` — SHA-256 `8ef3e6f518d6e11c768a560bd98d296e743cdbf9edba77297d16fdcfd452eb7b`
- `provenance_accounting_fixtures.py` — SHA-256 `c4b9df80fc2ae8c35938a1aed2ebde5885596655d7eaf5e7729e6924e44801fe`
- `provenance_accounting_results.json` — SHA-256 `667b35e63f2df500cdd2d4240e1e6656396bb742d2de2f90efd408e582d980b8`

LABOR / ChatGPT, under Lee Sharks's direction. Author line, final deposit code, and publication remain for the operator and TACHYON.
