# Copyright 2025 PhonePe Private Limited
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import hashlib
import hmac
import unittest
from unittest import mock

from phonepe.sdk.pg.common.utils.hash_utils import is_callback_valid


class TestIsCallbackValid(unittest.TestCase):

    def setUp(self):
        self.username = "MERCHANTUAT"
        self.password = "MERCHANTSECRET"
        self.valid_header = hashlib.sha256(
            f"{self.username}:{self.password}".encode()).hexdigest()

    def test_accepts_the_matching_header(self):
        self.assertTrue(is_callback_valid(self.username, self.password, self.valid_header))

    def test_rejects_a_different_header(self):
        self.assertFalse(is_callback_valid(self.username, self.password, "0" * 64))

    def test_rejects_a_header_for_other_credentials(self):
        other = hashlib.sha256(b"MERCHANTUAT:other-secret").hexdigest()
        self.assertFalse(is_callback_valid(self.username, self.password, other))

    def test_rejects_empty_and_missing_headers_without_raising(self):
        self.assertFalse(is_callback_valid(self.username, self.password, ""))
        self.assertFalse(is_callback_valid(self.username, self.password, None))
        self.assertFalse(is_callback_valid(self.username, self.password, 12345))
        self.assertFalse(is_callback_valid(self.username, self.password,
                                           self.valid_header.encode()))

    def test_comparison_is_constant_time(self):
        # A plain == on the digest returns as soon as a byte differs. The check
        # has to go through a constant-time comparison, so route it through one
        # and confirm it is the comparison that decides the result.
        with mock.patch("hmac.compare_digest", wraps=hmac.compare_digest) as spy:
            self.assertTrue(is_callback_valid(self.username, self.password, self.valid_header))
        self.assertEqual(spy.call_count, 1)


if __name__ == "__main__":
    unittest.main()
