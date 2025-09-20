"""
07_diagnostics_fzf: Use fzf-lua diagnostics actions

Your keybinds to use
- Open diagnostics: <leader>fd
- In picker: ctrl-e (toggle only errors), ctrl-q (send to quickfix), ctrl-y (copy to clipboard)
- Quickfix: :copen

Task
- Open diagnostics, select a few items, send to quickfix, open quickfix.
- Try toggling only errors with ctrl-e. Try yanking to clipboard with ctrl-y.

Hints
- Selection in fzf: <tab> toggles; alt-a toggles all; alt-s toggles one.

Expected result
- Quickfix contains selected diagnostics. Clipboard has yanked lines after ctrl-y.
"""


def instructions_diagnostics_fzf():
    """
    Steps:
    1) Press `<leader>fd` to open diagnostics.
    2) Use `<tab>` to select several entries; press `ctrl-q` to send to quickfix and `:copen`.
    3) Press `ctrl-e` to filter only errors, repeat selection if desired.
    4) Try `ctrl-y` to copy selected diagnostics to the system clipboard.
    """
    pass


def solution_expected_snippet() -> str:
    """
    value =  1

    def add(a, b):
        return a+  b

    print(add(1,2))
    """
    return solution_expected_snippet.__doc__ or ""

# --- Start code ---
value =  1  # double space after equals (flake8/E = style error)



def add(a, b):
    return a+  b  # spacing issues on purpose


print(add(1,2))
