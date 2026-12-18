# Agent notes

- Requires Python 3.14+ (`.python-version`, `pyproject.toml`); dependencies and the Pylint dev tool are managed with `uv` and `uv.lock`.
- Run from the repository root with `uv run python src/index.py` for the CLI or `uv run python src/index.py --web` for the Flask UI. `src/index.py` dispatches through `luo_peli.py`; game rules and scoring are in `kps.py` and `tuomari.py`.
- Verify lint with `uv run pylint src`. Settings are in `.pylintrc` (100-character lines); current source has existing Pylint findings, so this command currently exits below its 10/10 threshold.
- Flask tests live in `tests/` and use `unittest`; run them with `PYTHONPATH=src uv run python -m unittest discover -s tests`.
- This is a uv project: add dependencies with `uv add <pkg>`, run everything with `uv run ...`. Do not use pip.
- Reuse existing code as much as possible. Do NOT reimplement game logic: use `KiviPaperiSakset` and its subclasses, `Tuomari`, `Tekoaly`, `TekoalyParannettu` and the `luo_peli` factory. Refactor them if needed instead of duplicating.
- The app must not use port 5000 (reserved on macOS). Use e.g. port 5001.
- The web UI listens on port 5001. Set `FLASK_SECRET_KEY` for persistent sessions; if unset, the app generates a temporary secret and warns that sessions reset after restart.
- Browser acceptance tests use Robot Framework's Browser library in `tests/robot/`; install Python dependencies with `uv sync`, initialize Playwright browsers with `uv run rfbrowser init`, then run `uv run robot tests/robot` from the repository root. The suite starts and stops the Flask app itself on port 5001.
