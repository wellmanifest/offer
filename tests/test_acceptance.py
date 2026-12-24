import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "operations"))

from acceptance import acceptance_status, revision  # noqa: E402

EXAMPLES = ROOT / "examples" / "acceptance"


class AcceptanceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.v1 = (EXAMPLES / "offer.v1.json").read_bytes()
        self.v2 = (EXAMPLES / "offer.v2.json").read_bytes()
        self.accepted = json.loads((EXAMPLES / "acceptance.v1.json").read_text(encoding="utf-8"))

    def test_changed_price_is_not_covered_by_the_older_acceptance(self) -> None:
        self.assertEqual(acceptance_status(self.v1, self.accepted), "CURRENT")
        self.assertEqual(acceptance_status(self.v2, self.accepted), "REACCEPTANCE_REQUIRED")
        self.assertEqual(acceptance_status(self.v2, None), "NOT_ACCEPTED")

    def test_price_edited_without_a_version_bump_needs_a_new_acceptance(self) -> None:
        edited = self.v1.replace(b"1000", b"1001")
        self.assertNotEqual(edited, self.v1)
        self.assertEqual(revision(edited)["version"], self.accepted["version"])
        self.assertEqual(acceptance_status(edited, self.accepted), "REACCEPTANCE_REQUIRED")

    def test_invalid_records_are_errors_not_statuses(self) -> None:
        for change in (
            {"digest": "sha256:0"}, {"version": True}, {"version": "1"},
            {"schema": "other"}, {"offer_id": None}, {"price": 1000},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                acceptance_status(self.v1, {**self.accepted, **change})
        for catalog in (b"[]", b"{}", b'{"id":"x","version":true}', b"not json"):
            with self.subTest(catalog=catalog), self.assertRaises(ValueError):
                acceptance_status(catalog, self.accepted)


if __name__ == "__main__":
    unittest.main()
