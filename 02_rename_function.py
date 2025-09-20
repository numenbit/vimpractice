"""
02_rename_function: Rename `calc_total` -> `compute_total`

Your keybinds to use
- LSP rename: :lua vim.lsp.buf.rename()<CR> (cursor on symbol)
- References: grr (fzf-lua)
- Diagnostics: <leader>fd (open), ctrl-q (send to quickfix), :copen

Task
- Rename the function `calc_total` to `compute_total` and update callsites.

Hints
- Place cursor on `calc_total`, run rename, type `compute_total` and <CR>.
- Use `grr` to inspect references before/after.

Expected result
- Both the definition and the call in `invoice_amount` rename to `compute_total`.
"""


def instructions_rename_total():
    """
    Steps:
    1) Move cursor to `calc_total` in the definition.
    2) Run `:lua vim.lsp.buf.rename()<CR>`.
    3) Type `compute_total` and press `<CR>`.
    4) Optional: run `grr` to view references; they should match the new name.
    """
    pass


def solution_expected_snippet() -> str:
    """
    def compute_total(items: Iterable[int]) -> int:
        s = 0
        for x in items:
            s += x
        return s

    def invoice_amount(products: list[tuple[str, int]]) -> int:
        return compute_total(p[1] for p in products)
    """
    return solution_expected_snippet.__doc__ or ""

# --- Start code ---
from typing import Iterable


def calc_total(items: Iterable[int]) -> int:
    s = 0
    for x in items:
        s += x
    return s


def invoice_amount(products: list[tuple[str, int]]) -> int:
    return calc_total(p[1] for p in products)


amount = invoice_amount([("a", 3), ("b", 5)])
print("amount:", amount)
