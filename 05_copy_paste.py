"""
05_copy_paste: Use visual block and registers

Your keybinds to use
- Visual block: <C-v>
- System yank: <leader>y
- Paste: p / P

Task
- Copy the names (first column) from list_a into list_b with aligned formatting.

Hints
- Place cursor on the first character of the first name in list_a.
- Press <C-v>, go down to select the column of names, then `y` to yank.
- In list_b, create tuples like ("name", 0) and paste with alignment.
- Adjust spacing with `=` or insert-mode edits.

Expected result
- list_b contains the names from list_a, formatted similarly.
"""


def instructions_block_copy():
    """
    Steps:
    1) Move to the 'a' in "alpha".
    2) Press <C-v>, then go down 3 lines to cover alpha..delta.
    3) Use `$` then `l` to include the full names if needed, press `y`.
    4) Move to list_b area, type a template line and press `p` to paste names.
    5) Tweak alignment; repeat for numbers if you want.
    """
    pass


def solution_expected_snippet() -> str:
    """
    list_b = [
        ("alpha",  0),
        ("beta",   0),
        ("gamma",  0),
        ("delta",  0),
    ]
    """
    return solution_expected_snippet.__doc__ or ""

# --- Start code ---
list_a = [
    ("alpha",  10),
    ("beta",   20),
    ("gamma",  30),
    ("delta",  40),
]

list_b = [
    # Paste the names from list_a here, aligned to columns
]
