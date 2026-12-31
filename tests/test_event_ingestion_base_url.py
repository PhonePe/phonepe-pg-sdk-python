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

from unittest import TestCase

from phonepe.sdk.pg.common.constants.base_urls import SANDBOX_EVENT_INGESTION_BASE_URL
from phonepe.sdk.pg.env import Env, get_event_ingestion_base_url


class TestEventIngestionBaseUrl(TestCase):
    def test_sandbox_event_ingestion_uses_preprod_host(self):
        self.assertEqual(
            get_event_ingestion_base_url(Env.SANDBOX),
            "https://api-preprod.phonepe.com/apis/pg-sandbox",
        )
        self.assertEqual(
            SANDBOX_EVENT_INGESTION_BASE_URL,
            "https://api-preprod.phonepe.com/apis/pg-sandbox",
        )
