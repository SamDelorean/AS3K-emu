# SPDX-License-Identifier: BSD-3-Clause
"""Checks that every window text has a Spanish translation. Needs no ROMs."""
import ast
from pathlib import Path
import re
import unittest

from src.frontend.i18n import ES

FRONTEND = Path(__file__).resolve().parents[1] / "src/frontend"


class Translations(unittest.TestCase):
    def test_every_text_is_translated(self):
        used = {node.args[0].value
                for path in FRONTEND.glob("*.py")
                for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
                if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "tr"
                and isinstance(node.args[0], ast.Constant)}
        self.assertEqual(used - set(ES), set())

    def test_placeholders_match(self):
        for english, spanish in ES.items():
            self.assertEqual(sorted(re.findall(r"{\w+", english)),
                             sorted(re.findall(r"{\w+", spanish)), english)


if __name__ == "__main__":
    unittest.main()
