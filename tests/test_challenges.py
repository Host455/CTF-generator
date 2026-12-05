"""Validate the challenge set without starting the Streamlit UI."""
import unittest

from challenges import (
    web_challenges, crypto_challenges, forensics_challenges,
    binary_challenges, stego_challenges,
)


GROUPS = [web_challenges, crypto_challenges, forensics_challenges,
          binary_challenges, stego_challenges]
REQUIRED = {"id", "title", "difficulty", "points", "description", "flag"}


class ChallengeDataTests(unittest.TestCase):
    def test_all_categories_have_challenges(self):
        self.assertTrue(all(group for group in GROUPS))

    def test_challenge_ids_are_unique(self):
        ids = [item["id"] for group in GROUPS for item in group]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_challenge_has_required_fields(self):
        for group in GROUPS:
            for item in group:
                self.assertTrue(REQUIRED <= item.keys())
                self.assertIsInstance(item["points"], int)
                self.assertGreater(item["points"], 0)
                self.assertIn(item["difficulty"], ("Easy", "Medium", "Hard"))
                self.assertIsInstance(item["flag"], str)
                self.assertTrue(item["flag"])


if __name__ == "__main__":
    unittest.main()
