"""Regression test for the upstream Pillow CVE-2026-137940 fix."""

import unittest

from PIL import Image, ImageMath


class TestPillowImageMathOverflowFix(unittest.TestCase):
    def test_int32_min_division_and_modulo_by_minus_one(self):
        minimum = Image.new("I", (1, 1), -(2**31))
        minus_one = Image.new("I", (1, 1), -1)

        division = ImageMath.lambda_eval(
            lambda args: args["M"] / args["N"],
            M=minimum,
            N=minus_one,
        )
        modulo = ImageMath.lambda_eval(
            lambda args: args["M"] % args["N"],
            M=minimum,
            N=minus_one,
        )

        self.assertEqual(division.getpixel((0, 0)), -(2**31))
        self.assertEqual(modulo.getpixel((0, 0)), 0)


if __name__ == "__main__":
    unittest.main()
