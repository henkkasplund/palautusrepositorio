# query-language – agent instructions

- uv project, Python 3.14. Run commands from this directory. Install deps with `uv sync`.
- Run the program with `uv run python src/index.py`. It fetches player data from the network.
- Put under `src/tests` and run with `uv run pytest`.
- Matchers (`And`, `Or`, `Not`, `All`, `PlaysIn`, `HasAtLeast`, `HasFewerThan`) are in `src/matchers.py`.
- `QueryBuilder` in `src/query_builder.py` is immutable: every method returns a new builder.
- Work only in this directory.
