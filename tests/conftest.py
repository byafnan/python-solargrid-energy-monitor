"""Test helper: runs a notebook's code cells as a console program with scripted keyboard input."""
import builtins
import contextlib
import io
import json
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]


def notebook_code(name):
    """Return the notebook's code cells joined into one program."""
    cells = json.loads((ROOT / name).read_text(encoding="utf-8"))["cells"]
    return "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")


def run_notebook(name, inputs, workdir=None):
    """Run the notebook with `inputs` typed at each prompt and return everything it printed.

    Each answer is echoed after its prompt, as it would appear in a console.
    Fails if the program asks for more input than given, or leaves answers unused.
    """
    code = notebook_code(name)
    answers = iter(inputs)
    out = io.StringIO()

    def fake_input(prompt=""):
        value = next(answers, None)
        if value is None:
            raise AssertionError(f"program asked for more input after: {prompt!r}")
        print(f"{prompt}{value}")
        return value

    old_input, old_cwd = builtins.input, os.getcwd()
    builtins.input = fake_input
    try:
        if workdir:
            os.chdir(workdir)
        with contextlib.redirect_stdout(out):
            exec(compile(code, name, "exec"), {"__name__": "__main__"})
    finally:
        builtins.input = old_input
        os.chdir(old_cwd)

    leftover = list(answers)
    assert not leftover, f"inputs never used: {leftover}"
    return out.getvalue()
