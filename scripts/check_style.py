"""Fail when Python files contain comments or lines longer than 100 characters.

Docstrings are the only allowed form of in-code documentation. Run with
``python -m scripts.check_style``.
"""

import io
import sys
import tokenize
from pathlib import Path

MAX_LINE_LENGTH = 100
SOURCE_DIRECTORIES = ("app", "alembic", "scripts", "tests")


def find_violations(path: Path) -> list[str]:
    """Report comments and long lines in one file.

    Args:
        path: Python source file.

    Returns:
        Human readable violations, empty when the file is clean.
    """
    source = path.read_text(encoding="utf-8")
    problems = [
        f"{path}:{number}: line is {len(line)} characters (max {MAX_LINE_LENGTH})"
        for number, line in enumerate(source.splitlines(), start=1)
        if len(line) > MAX_LINE_LENGTH
    ]
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        problems.extend(
            f"{path}:{token.start[0]}: comment found, use a docstring instead"
            for token in tokens
            if token.type == tokenize.COMMENT
        )
    except (tokenize.TokenError, SyntaxError) as exc:
        problems.append(f"{path}: could not be tokenised ({exc})")
    return problems


def main() -> int:
    """Check every Python file in the source directories.

    Returns:
        ``0`` when clean, ``1`` otherwise.
    """
    files = [
        path
        for directory in SOURCE_DIRECTORIES
        if Path(directory).is_dir()
        for path in sorted(Path(directory).rglob("*.py"))
    ]
    problems = [problem for path in files for problem in find_violations(path)]
    for problem in problems:
        sys.stdout.write(problem + "\n")
    sys.stdout.write(f"Checked {len(files)} files, {len(problems)} problems\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
