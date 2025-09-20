"""
04_fstring_quotes: Switch f-string quotes to single quotes

Your keybinds to use
- Change inside quotes: ci' or ci"
- mini.surround: change surrounding quotes quickly
- Grep with fzf-lua: <leader>fg to find f" patterns

Task
- Convert all double-quoted f-strings to single-quoted equivalents.

Hints
- Place cursor inside quotes, use `ci"` then type 'content' (single-quoted).
- Or use mini.surround to change surrounding `"` to `'` around the string.
- For many lines, consider a substitution: :%s/\vf"(.*)"/f'\1'/g

Expected result
- All `f"..."` become `f'...'`.
"""


def instructions_change_quotes():
    """
    Steps:
    1) On line with `print(f"Hello, {name}! ...")`, move inside quotes and do `ci"`.
    2) Type: Hello, {name}! Welcome to {lang}. and ensure single quotes.
    3) On the return line, repeat with `ci"` and enter `{user} -> {product}` with single quotes.
    """
    pass


def solution_expected_snippet() -> str:
    """
    name = 'Ada'
    lang = 'Python'
    print(f'Hello, {name}! Welcome to {lang}.')

    def greet(user: str, product: str) -> str:
        return f'{user} -> {product}'
    """
    return solution_expected_snippet.__doc__ or ""

# --- Start code ---
name = "Ada"
lang = "Python"
print(f"Hello, {name}! Welcome to {lang}.")

def greet(user: str, product: str) -> str:
    return f"{user} -> {product}"
