import os
import tempfile
import unittest
from unittest.mock import patch

os.environ["LIMAN_CODE_PEPPER"] = "test-only-pepper-value-with-more-than-32-characters"

import database
from database import initialize, connect
from code_generator import generate_code, hash_code, issue_code
from code_validator import redeem

class CodeSecurityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db_patch = patch.object(database, "DB_PATH", os.path.join(self.temp.name, "test.sqlite3"))
        self.db_patch.start()
        initialize()

    def tearDown(self):
        self.db_patch.stop()
        self.temp.cleanup()

    def test_code_has_exactly_ten_alphanumeric_characters(self):
        code = generate_code()
        self.assertEqual(len(code.replace("-", "")), 10)
        self.assertTrue(all(c.isalnum() for c in code.replace("-", "")))
        self.assertEqual(len(hash_code(code)), 64)

    def test_code_is_single_use_and_grants_thirty_days_from_redeem(self):
        code = issue_code("PLUS", "owner-test")
        result = redeem(code, "user-1")
        self.assertTrue(result["ok"])
        self.assertEqual(result["plan"], "PLUS")
        self.assertEqual(result["expires_at"] - result["activated_at"], 30 * 86400)
        second = redeem(code, "user-2")
        self.assertFalse(second["ok"])
        self.assertIn("utilizado", second["error"])

    def test_invalid_code_is_rejected(self):
        result = redeem("NOT-A-REAL-CODE", "user-1")
        self.assertFalse(result["ok"])

    def test_revoked_code_cannot_be_redeemed(self):
        code = issue_code("PRO", "owner-test")
        digest = hash_code(code)
        with connect() as db:
            db.execute("UPDATE redeem_codes SET revoked_at=1 WHERE code_hash=?", (digest,))
        result = redeem(code, "user-1")
        self.assertFalse(result["ok"])
        self.assertIn("revogado", result["error"])

    def test_expired_code_cannot_be_redeemed(self):
        code = issue_code("PRO", "owner-test")
        digest = hash_code(code)
        with connect() as db:
            db.execute("UPDATE redeem_codes SET expires_at=1 WHERE code_hash=?", (digest,))
        result = redeem(code, "user-1")
        self.assertFalse(result["ok"])
        self.assertIn("expirou", result["error"])

if __name__ == "__main__":
    unittest.main()
