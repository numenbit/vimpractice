"""
08_git_tools: Practice Diffview and Gitsigns

Your keybinds to use (from your config)
- Diffview:
  - Open diff: <leader>gd  -> :DiffviewOpen
  - File history (current): <leader>gf -> :DiffviewFileHistory
  - In view: <tab>/<s-tab> next/prev entry; [x/ ]x conflicts; gf open file in tab
  - In file panel: s stage/unstage; S stage all; U unstage all; X restore; L commit log
- Gitsigns:
  - Navigate hunks: ]c / [c
  - Stage/reset hunk: <leader>hs / <leader>hr (works in visual selection too)
  - Stage buffer: <leader>hS; Undo stage: <leader>hu; Reset buffer: <leader>hR
  - Preview hunk: <leader>hp; Blame line: <leader>hb; Toggle blame: <leader>tb
  - Diff this: <leader>hd (or with ~: <leader>hD)
  - Textobject: ih (select hunk in operator-pending/visual)

Tasks
1) Make an edit in this file, then use Gitsigns to preview and stage the hunk.
2) Open Diffview (<leader>gd), navigate entries with <tab>/<s-tab>, and inspect the diff.
3) Use <leader>gf for file history, open a commit in Diffview, and scroll panels.

Hints
- Use `:h gitsigns.txt` and `:h diffview.nvim` for full docs.
- In Diffview panels, `?` opens contextual help, and many mappings differ per panel.

Expected result
- You can stage/reset hunks from within the buffer using Gitsigns.
- You can open and navigate Diffview diffs and file history comfortably.
"""


def instructions_git_tools():
    """
    Steps:
    1) Edit this file to introduce a change, then:
       - Preview the hunk: `<leader>hp`
       - Stage the hunk: `<leader>hs` (or visual-select range and `<leader>hs`)
       - Undo stage if needed: `<leader>hu`
    2) Open Diffview: `<leader>gd`. Use `<tab>` to switch to next file entry.
    3) Close Diffview if needed with `:DiffviewClose`.
    4) Browse file history with `<leader>gf`; select an entry and hit `<leader>d` (as configured) to open in Diffview.
    """
    pass


def example_change_for_hunk_preview() -> str:
    """
    Make a small change below (then revert) to generate a hunk for Gitsigns.
    e.g., change the returned string to something else and preview the hunk with `<leader>hp`.
    """
    return "original"
