# PEANUTS(upstream-candidate): registered jump-table regression tests
"""Registered jump-table fallback without game files."""
import ast
import struct
import unittest
from pathlib import Path

source = Path(__file__).resolve().parents[1] / 'patch_nso.py'
tree = ast.parse(source.read_text())
scope = {'struct': struct}

exec(compile(ast.Module(
    body=[n for n in tree.body
          if isinstance(n, ast.FunctionDef)
          and n.name == 'registered_jump_table'],
    type_ignores=[]), str(source), 'exec'), scope)

resolve = scope['registered_jump_table']


class RegisteredJumpTables(unittest.TestCase):
    def setUp(self):
        self.image = bytearray(0x100)
        self.targets = [0x10, 0x14, 0x18]
        self.tables = {0x0c: (0x80, self.targets)}
        for i, target in enumerate(self.targets):
            struct.pack_into('<i', self.image,
                             0x80 + 4*i, target - 0x80)

    def run_table(self, address=0x0c, ro=(0x80, 0x40),
                  fa=0, fb=0x40):
        return resolve(self.tables, address,
                       self.image, ro, fa, fb)

    def test_valid_table(self):
        self.assertEqual(self.run_table(), self.targets)

    def test_unknown_dispatch(self):
        self.assertIsNone(self.run_table(address=0x20))

    def test_wrong_table_contents(self):
        struct.pack_into('<i', self.image, 0x80, 0)
        self.assertIsNone(self.run_table())

    def test_table_outside_rodata(self):
        self.assertIsNone(self.run_table(ro=(0x80, 4)))

    def test_target_outside_function(self):
        self.assertIsNone(self.run_table(fb=0x18))

    def test_unregistered_build(self):
        self.tables = {}
        self.assertIsNone(self.run_table())

    def test_truncated_image(self):
        self.image = self.image[:0x84]
        self.assertIsNone(self.run_table())


if __name__ == '__main__':
    unittest.main()
