#!/usr/bin/env python3
# windows-compat: ignore-file
"""Проба-свідок: сценарії не залежать від сталої назви python і не друкують у cp1251.

Дві речі, що ламаються на Windows і мовчать про це:

1. `subprocess.run(['python', …])` кличе те, що знайдеться в PATH, а не той
   інтерпретатор, який запустив сценарій. На Windows і в багатьох теках це
   не те саме, а без `check=True` провал перевіряча ще й не зупиняє роботу.
   Правильно — `sys.executable` і `check=True`.
2. `print` із деванаґарі в stdout валить сценарій на консолі Windows:
   `UnicodeEncodeError: 'charmap' codec can't encode character '\\u0101'`.
"""

import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LITERAL_PYTHON = re.compile(r"""subprocess\.\w+\(\s*\[\s*['"](python3?|py)['"]""")


def python_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in files:
            if name.endswith(".py"):
                yield os.path.join(base, name)


class WindowsScriptsTests(unittest.TestCase):
    def test_no_script_calls_a_literal_python_name(self):
        offenders = []
        for path in python_files():
            if os.path.abspath(path) == os.path.abspath(__file__):
                continue
            with open(path, encoding="utf-8") as handle:
                for number, line in enumerate(handle, 1):
                    if LITERAL_PYTHON.search(line):
                        offenders.append(f"{os.path.relpath(path, ROOT)}:{number}")
        self.assertEqual([], offenders, "клич sys.executable, а не сталу назву python")

    def test_survey_prints_devanagari_on_a_cp1251_console(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1251")
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "prototype", "survey_7bit.py")],
            cwd=ROOT, capture_output=True, encoding="utf-8", errors="replace",
            env=env, check=False,
        )
        self.assertEqual(0, proc.returncode, proc.stderr[-400:])


if __name__ == "__main__":
    unittest.main()
