# Copyright 2026 Nevarda Smith.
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

#===============================================================
# AI in 5 Days - Constitution, Guardrail Policies & Structured Schemas
#===============================================================

# DISCLAIMER & WARNING:
# This software is a developer training prototype created strictly for educational
# evaluation and demonstration purposes under the Apache 2.0 license. It is NOT
# certified or intended for production use.

"""Discovery & URL Ingestion tools with SSRF protection (app/tools/discovery.py)."""

from ..agent_discovery import (
    CustomerContextSchema,
    IngestSourcesInput,
    IngestSourcesOutput,
    _is_safe_public_url,
    ingest_customer_sources,
)

__all__ = [
    "CustomerContextSchema",
    "IngestSourcesInput",
    "IngestSourcesOutput",
    "_is_safe_public_url",
    "ingest_customer_sources",
]
