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

"""Production FastAPI Entrypoint with OpenTelemetry & Health Probes (app/fast_api_app.py)."""

import os
from typing import Any

from fastapi import FastAPI
from google.adk.cli.fast_api import get_fast_api_app

from .telemetry import AUDIT_LOG_BUFFER, configure_opentelemetry
from .tools.matcher import DEFAULT_DB_PATH

configure_opentelemetry(service_name="agy-rpd-scoping-agent")

AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOW_ORIGINS = [
    origin.strip()
    for origin in os.environ.get("RPD_ALLOW_ORIGINS", "http://127.0.0.1:8000,http://localhost:8000").split(",")
    if origin.strip()
]

app: FastAPI = get_fast_api_app(
    agents_dir=AGENT_DIR,
    allow_origins=ALLOW_ORIGINS,
    web=True,
)


@app.get("/healthz")
def healthz() -> dict[str, Any]:
    """Production liveness and repository readiness probe."""
    db_exists = os.path.exists(DEFAULT_DB_PATH)
    return {
        "status": "ok" if db_exists else "degraded",
        "service": "agy-rpd-scoping-agent",
        "repository_db_ready": db_exists,
        "audit_events_logged": len(AUDIT_LOG_BUFFER),
    }
