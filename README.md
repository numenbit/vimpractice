# Neovim Practice (Python + Git/Diagnostics)

A focused practice set to build muscle memory with your exact keymaps.
Each exercise file includes:
- Top docstring: keybinds, task, hints, expected result
- `instructions_*()` function: step-by-step solution with your keybinds
- `solution_expected_snippet()` function: the expected final code snippet

## Quick Start
- Open: `nvim /Users/joevallejo/dev/vimpractice`
- Run through files `01_*.py` → `08_*.py`
- Solutions live in each file’s docstrings for reference

## Keymaps Cheat Sheet (from your config)
- LSP:
  - Definition: `gd` (fzf-lua if available), back: `<C-o>`
  - References: `grr` (fzf-lua)
  - Rename: `:lua vim.lsp.buf.rename()<CR>` (cursor on symbol)
- Diagnostics (fzf-lua):
  - Open: `<leader>fd`
  - In picker: `ctrl-q` send to quickfix, `ctrl-e` only errors, `ctrl-y` yank selected to clipboard
  - FZF selection helpers: `<tab>` toggle, `alt-a` toggle-all, `alt-s` toggle one, `ctrl-i` toggle preview
- Visual move lines: `J` (down) / `K` (up) in Visual Mode
- Clipboard: `<leader>y` yank to system, `<leader>d` delete to system
- Diffview:
  - Open diff: `<leader>gd` → `:DiffviewOpen`
  - File history (current file): `<leader>gf` → `:DiffviewFileHistory`
  - In view: `<tab>/<s-tab>` next/prev entry, `[x`/`]x` conflicts, `gf` open file in tab, `?` help
  - In file panel: `s` stage/unstage, `S` stage all, `U` unstage all, `X` restore, `L` commit log
- Gitsigns:
  - Navigate hunks: `]c` / `[c`
  - Stage/reset hunk: `<leader>hs` / `<leader>hr` (also works with a visual range)
  - Stage buffer: `<leader>hS` · Undo stage: `<leader>hu` · Reset buffer: `<leader>hR`
  - Preview hunk: `<leader>hp` · Blame line: `<leader>hb` · Toggle blame: `<leader>tb`
  - Diff this: `<leader>hd` (vs index) · Diff this `~`: `<leader>hD`
  - Text object: `ih` (select hunk in `o`/visual mode)

## Exercises Checklist
1) `01_move_functions.py` — Move a whole function using Visual-Line + `J/K`
2) `02_rename_function.py` — LSP rename (`:lua vim.lsp.buf.rename()`) + `grr`
3) `03_copy_args_new_func.py` — Yank args (`yi(`), paste, extend signature
4) `04_fstring_quotes.py` — Change f-string quotes (ci"/ci' or mini.surround)
5) `05_copy_paste.py` — Visual block (`<C-v>`) column copy/paste and align
6) `06_lsp_nav.py` — `gd` to definition, `<C-o>` back, `grr` references
7) `07_diagnostics_fzf.py` — `<leader>fd`, select, `ctrl-q` → quickfix, `ctrl-e/ctrl-y`
8) `08_git_tools.py` — Gitsigns hunk ops + Diffview diff/history navigation

## Tips
- Formatting: conform.nvim formats on save (Lua via `stylua`, Python via `ruff_format`)
- Searching: `FzfLua` bindings (`<leader>ff`, `<leader>fg`, `z=`) are available
- If rename doesn’t trigger across files, ensure pyright is active or try from a callsite
- When in Diffview, `?` opens contextual help; keymaps change per panel
- For larger refactors, use diagnostics picker → `ctrl-q` to collect into quickfix and iterate

Have ideas for more drills (macros, registers, textobjects)? Add a new `09_*.py` and I’ll populate it.
