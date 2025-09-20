"""
01_move_functions: Move function `helper` below `main`

Your keybinds to use
- Visual move lines: in Visual mode J (down) / K (up)
- System clipboard: <leader>y (yank), <leader>d (delete to "+)
- Search: /pattern <CR> and n / N to jump

Task
- Move the whole `helper` function to appear AFTER `main`.

Hints
- Start Visual Line with V on the def line, expand with j until the blank line after the function, then J to move down.
- Alternative: Use Ex move: :'<,'>move /\V^def main
- You can also mark start/end with ma and mb, then visually reselect with `v` + `'a`/`'b`.
"""


def instructions_move_helper():
    """
    Steps (using your keybinds):
    1) Place cursor on line with `def helper`.
    2) Press `V` to start Visual Line selection.
    3) Press `j` repeatedly to include the entire function (down to the blank line after it).
    4) Press `J` (your visual move-down mapping) until the block is below `def main`.
    5) Press `<Esc>` to exit Visual mode. Done.

    Alternatives:
    - Ex command using marks:
      a) `ma` on `def helper` (start). Move to the blank line after the function, `mb` (end).
      b) `:'a,'bmove /\V^def main` then press `<CR>`.

    - Ex command using visual selection:
      a) Select as in steps 1-3, then type `:move /\V^def main<CR>`.
    """
    pass


def solution_expected_layout() -> str:
    """
    Final layout (helper below main):

    def main(name: str) -> None:
        greeting = f"hello, {name}!"
        print(helper(greeting))

    def helper(msg: str) -> str:
        data = msg.strip().title()
        return f"[HELPER] {data}"

    if __name__ == "__main__":
        main("world")
    """
    return solution_expected_layout.__doc__ or ""


# --- Start code (unsolved) ---

def helper(msg: str) -> str:
    data = msg.strip().title()
    return f"[HELPER] {data}"


def main(name: str) -> None:
    greeting = f"hello, {name}!"
    print(helper(greeting))


if __name__ == "__main__":
    main("world")
