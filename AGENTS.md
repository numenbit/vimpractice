# AGENTS Guide (Python Neovim Practice)
Build/Run: No build step; run scripts with Python 3.10+ (e.g., `python 01_move_functions.py`).
Lint: `ruff check .` (audit) · `ruff check --fix .` (auto-fix) · Format: `ruff format .`.
Type check: Prefer `pyright .`; optional `mypy .`.
Tests: None included; if you add them, run `pytest -q`; single test: `pytest -q tests/test_file.py::test_case -k "pattern" -vv`.
Imports: stdlib → third-party → local; absolute imports; one per line; avoid `*`; constants may be aliased (e.g., `from math import pi as PI`).
Formatting: Follow Ruff Formatter defaults (line length 88); keep diffs small; do not blanket-format exercises unless requested.
Strings: Prefer single quotes; use f-strings; follow exercise 04 (convert `f"..."` to `f'...'` unless escaping is clearer).
Types: Use built-in generics (`list[str]`, `dict[str, int]`); prefer `X | None` over `Optional[X]`; annotate public functions.
Naming: snake_case for vars/functions, PascalCase for classes, UPPER_SNAKE_CASE for constants; module filenames lowercase.
Errors: Raise specific exceptions with clear messages; avoid bare `except`; don’t swallow errors; return explicit values.
Docstrings: Keep top-of-file exercise docstrings; function docstrings brief (purpose/args/returns).
Python: Target 3.10+ features (union `|`, built-in generics); ensure editor LSP `pyright` is active.
Git: Make focused commits; avoid committing bulk auto-fixes that erase intentional drill issues.
Diagnostics drill: `07_*` intentionally has spacing/style errors; don’t auto-fix unless the drill calls for it.
Project layout: Place tests under `tests/`; consider `pyproject.toml` for Ruff/Mypy config when tests are introduced.
Editor tooling: Repo assumes conform.nvim (Python via `ruff_format`); match CLI tools when formatting outside editor.
Cursor/Copilot: No `.cursor/rules/` or `.github/copilot-instructions.md` present.
Quick run tip: `python -X dev 04_fstring_quotes.py` to run with debug checks.
See `README.md` for keymaps and exercise flow.