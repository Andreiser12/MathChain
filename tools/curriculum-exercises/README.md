# Curriculum exercise generator

Generates the 9 practice exercises (3 Easy, 3 Medium, 3 Hard) for every formula in the Algebra,
Calculus, Trigonometry and Geometry chapters. The exercises are original and parametric, written in
the style of the UPB admission problems. None is copied from a book or from a past exam.

| File | Purpose |
| --- | --- |
| `exlib.py` | small DSL: `X(...)` defines an exercise, `F(code, requirement, 9 exercises)` defines a formula |
| `helpers.py` | shared requirement texts and shortcuts for integrals, derivatives and limits |
| `content_*.py` | the exercises, one module per topic group |
| `gen.py` | writes the exercises into `Mathchain.Blazor/wwwroot/data/curriculum/*.json` and the sympy cross-checks into `checks.json` |
| `verify.py` | sympy cross-check of the engine's answers (some checks are just the closed-form answer and only confirm the engine evaluates it); it reads a JSONL dump of generated exercises (made with a throwaway console harness over `ExerciseGenerator`, which is not included) |
| `push_db.py` | copies the generated exercises into `CurriculumFormulas.ExercisesJson` (dry run by default) |

The 19 formulas that already had hand-written exercises (`algebra_calcul_prescurtat`, the
remarkable limits with embedded solutions and `calculus_basicformulas-f1`) are not touched.

## Regenerate

    pip install sympy mpmath
    python gen.py                      # all modules
    python gen.py content_trig         # one module

## Push to the database

    pip install "psycopg[binary]"
    set MATHCHAIN_DB=postgresql://USER:PASSWORD@HOST:5432/postgres
    python push_db.py                  # dry run: shows what would change
    python push_db.py --apply          # writes in one transaction

The connection string must be a `postgresql://` URI (not the Npgsql `Host=...;Password=...`
form from appsettings), and special characters in the password must be URL-encoded. Rows that
are empty or still hold the old 3 placeholder exercises are replaced. Rows with other (custom)
exercises are skipped unless `--overwrite` is given. The
update goes straight to the database, so the IPFS chapter snapshots are not refreshed until a
chapter is saved from the app.
