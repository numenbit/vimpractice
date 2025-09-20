"""
06_lsp_nav: Navigate to definition and references

Your keybinds to use
- Definition: gd (fzf-lua if available), back: <C-o>
- References: grr (fzf-lua)

Task
- Jump to the definition of PI, return, and list references to `area`.

Hints
- Place cursor on `PI`, press `gd`, then `<C-o>` to jump back.
- Cursor on `area`, press `grr` to show references via fzf-lua.

Expected result
- You can navigate swiftly between definitions and references.
"""


def instructions_lsp_nav():
    """
    Steps:
    1) On `PI`, press `gd` to open definition; review then `<C-o>` to return.
    2) On `area`, use `grr` to list references and navigate.
    """
    pass


def solution_expected_snippet() -> str:
    """
    from math import pi as PI

    def area(r: float) -> float:
        return PI * r * r

    def uses_area(a: float) -> float:
        return area(a) + area(a + 1)
    """
    return solution_expected_snippet.__doc__ or ""

# --- Start code ---
from math import pi as PI


def area(r: float) -> float:
    return PI * r * r


def uses_area(a: float) -> float:
    return area(a) + area(a + 1)
