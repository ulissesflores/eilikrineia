"""The numbers drawn in the README pictures are the numbers of the code. Standard library only."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import eilikrineia as ek  # noqa: E402


class BrandNumbers(unittest.TestCase):
    """``assets/brand/numbers.json`` is written by ``make_brand.py`` from the constants of the code."""

    def test_sheet_matches_the_code(self):
        """A constant that changes must fail here until the pictures are drawn again."""
        sheet = json.loads((ROOT / "assets" / "brand" / "numbers.json").read_text(encoding="utf-8"))
        self.assertEqual(
            sheet,
            {
                "hash_hex": len(ek.GENESIS_PREV),
                "roles": len(ek.ROLES),
                "excerpt_chars": ek.MAX_EXCERPT,
                "sample_pct": round(ek.SAMPLE_RATE * 100),
            },
        )

    def test_hash_length_is_sha256_in_hex(self):
        """The first card says a hash is 64 hexadecimal characters: that is SHA-256."""
        self.assertEqual(len(ek.GENESIS_PREV), 64)


if __name__ == "__main__":
    unittest.main()
