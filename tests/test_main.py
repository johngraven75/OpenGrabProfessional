import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from opengrabprofessional.main import build_parser, main


class TestMain(unittest.TestCase):
    def test_help_exits_zero(self):
        with self.assertRaises(SystemExit) as ctx:
            main(["--help"])
        self.assertEqual(ctx.exception.code, 0)

    def test_version_exits_zero(self):
        with self.assertRaises(SystemExit) as ctx:
            main(["--version"])
        self.assertEqual(ctx.exception.code, 0)

    def test_parser_defaults(self):
        args = build_parser().parse_args([])
        self.assertIsNone(args.cli)
        self.assertIsNone(args.folder)

    def test_parser_cli(self):
        args = build_parser().parse_args(["--cli", "https://example.com/v"])
        self.assertEqual(args.cli, "https://example.com/v")


if __name__ == "__main__":
    unittest.main()
