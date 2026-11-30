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

"""Unified tools package for the RPD Transformation Engine (app/tools/__init__.py)."""

from typing import Any

from .matcher import (
    DEFAULT_DB_PATH,
    DEVELOPMENT_OR_EXCLUDED_KEYWORDS,
    INVALID_REF_VALUES,
    VALID_DEPLOYED_STATUSES,
    MatchUseCasesInput,
    RankedUseCasePool,
    UseCaseCandidate,
    _connect_readonly_sqlite,
    _extract_stem_variants,
    is_deployed_and_not_in_development,
    load_repository_from_sqlite,
    match_and_score_use_cases,
    normalize_repository_columns,
)


def __getattr__(name: str) -> Any:
    if name in (
        "CustomerContextSchema",
        "IngestSourcesInput",
        "IngestSourcesOutput",
        "_is_safe_public_url",
        "ingest_customer_sources",
    ):
        from . import discovery

        return getattr(discovery, name)
    if name in (
        "ApprovedUseCases",
        "present_candidates_for_review",
        "submit_approved_use_cases",
    ):
        from . import hitl

        return getattr(hitl, name)
    if name in (
        "ExtractValueInput",
        "VerifiedKpiRecord",
        "UseCaseValueAnalysis",
        "ValueAnalysisDossier",
        "extract_verified_value_and_kpis",
    ):
        from . import value_tools

        return getattr(value_tools, name)
    if name in (
        "KpiAchievedItem",
        "TransformationReportItem",
        "TransformationOpportunityReport",
        "synthesize_transformation_report",
    ):
        from . import synthesizer

        return getattr(synthesizer, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "CustomerContextSchema",
    "IngestSourcesInput",
    "IngestSourcesOutput",
    "_is_safe_public_url",
    "ingest_customer_sources",
    "DEFAULT_DB_PATH",
    "DEVELOPMENT_OR_EXCLUDED_KEYWORDS",
    "INVALID_REF_VALUES",
    "VALID_DEPLOYED_STATUSES",
    "MatchUseCasesInput",
    "UseCaseCandidate",
    "RankedUseCasePool",
    "_connect_readonly_sqlite",
    "_extract_stem_variants",
    "is_deployed_and_not_in_development",
    "load_repository_from_sqlite",
    "normalize_repository_columns",
    "match_and_score_use_cases",
    "ApprovedUseCases",
    "present_candidates_for_review",
    "submit_approved_use_cases",
    "ExtractValueInput",
    "VerifiedKpiRecord",
    "UseCaseValueAnalysis",
    "ValueAnalysisDossier",
    "extract_verified_value_and_kpis",
    "KpiAchievedItem",
    "TransformationReportItem",
    "TransformationOpportunityReport",
    "synthesize_transformation_report",
]
