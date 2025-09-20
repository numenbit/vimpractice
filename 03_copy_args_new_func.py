"""
03_copy_args_new_func: Copy args and create a new function

Your keybinds to use
- Yank inside parentheses: yi(
- Paste: p / P
- mini.surround: change/add/remove surrounding pairs

Task
- Copy the argument list from `send_email` and create a new function below:
  `send_email_with_cc(<same args>, cc: list[str] | None = None)`
- Reuse the signature via yank-paste and adjust types/defaults.

Hints
- Move inside `send_email(...)` and press `yi(` to yank args.
- Write `def send_email_with_cc():` then move inside `()` and press `p`.
- Add `, cc: list[str] | None = None` then implement a small print.

Expected result
- A new function with the expanded signature. Optionally call it at bottom.
"""


def instructions_copy_args():
    """
    Steps:
    1) Place cursor inside `send_email` params and press `yi(`.
    2) Create a new line below and type `def send_email_with_cc():`.
    3) Move cursor between parentheses and press `p` to paste args.
    4) Append `, cc: list[str] | None = None`.
    5) Implement a simple body printing `cc` and forwarding to `send_email` if needed.
    """
    pass


def solution_expected_snippet() -> str:
    """
    def send_email_with_cc(to: str, subject: str, body: str, urgent: bool = False, cc: list[str] | None = None) -> None:
        print(f"cc={cc}")
        send_email(to, subject, body, urgent=urgent)
    """
    return solution_expected_snippet.__doc__ or ""

# --- Start code ---
from typing import Optional, List


def send_email(to: str, subject: str, body: str, urgent: bool = False) -> None:
    print(f"to={to} subject={subject} urgent={urgent}")
    print(body)


# Add function below using copied args
