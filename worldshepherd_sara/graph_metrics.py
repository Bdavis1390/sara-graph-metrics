# SPDX-FileCopyrightText: 2026 Brandon Ray Davis
# SPDX-License-Identifier: MIT

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Optional


@dataclass(frozen=True)
class GraphScore:
    entity_precision: float
    entity_recall: float
    relationship_precision: float
    relationship_recall: float
    unsupported_entities: tuple[str, ...]
    unsupported_relationships: tuple[str, ...]
    missed_entities: tuple[str, ...]
    missed_relationships: tuple[str, ...]


def _safe_ratio(numerator: int, denominator: int) -> float:
    return 1.0 if denominator == 0 and numerator == 0 else (
        0.0 if denominator == 0 else numerator / denominator
    )


def score_graph(
    *,
    expected_entities: Iterable[str],
    predicted_entities: Iterable[str],
    expected_relationships: Iterable[str],
    predicted_relationships: Iterable[str],
) -> GraphScore:
    expected_e = set(expected_entities)
    predicted_e = set(predicted_entities)
    expected_r = set(expected_relationships)
    predicted_r = set(predicted_relationships)

    entity_true_positive = len(expected_e & predicted_e)
    relationship_true_positive = len(expected_r & predicted_r)

    return GraphScore(
        entity_precision=_safe_ratio(entity_true_positive, len(predicted_e)),
        entity_recall=_safe_ratio(entity_true_positive, len(expected_e)),
        relationship_precision=_safe_ratio(
            relationship_true_positive, len(predicted_r)
        ),
        relationship_recall=_safe_ratio(
            relationship_true_positive, len(expected_r)
        ),
        unsupported_entities=tuple(sorted(predicted_e - expected_e)),
        unsupported_relationships=tuple(sorted(predicted_r - expected_r)),
        missed_entities=tuple(sorted(expected_e - predicted_e)),
        missed_relationships=tuple(sorted(expected_r - predicted_r)),
    )

@dataclass(frozen=True)
class MetricCounts:
    """Exact set-count denominators; zero-denominator rates are undefined."""
    true_positive: int
    predicted_count: int
    expected_count: int

    @property
    def precision(self) -> Optional[float]:
        return self.true_positive / self.predicted_count if self.predicted_count else None

    @property
    def recall(self) -> Optional[float]:
        return self.true_positive / self.expected_count if self.expected_count else None


@dataclass(frozen=True)
class GraphScoreEvidence:
    legacy: GraphScore
    entities: MetricCounts
    relationships: MetricCounts


def score_graph_with_counts(
    *,
    expected_entities: Iterable[str],
    predicted_entities: Iterable[str],
    expected_relationships: Iterable[str],
    predicted_relationships: Iterable[str],
) -> GraphScoreEvidence:
    """Preserve score_graph's compatibility convention alongside defined rates."""
    ee, pe = set(expected_entities), set(predicted_entities)
    er, pr = set(expected_relationships), set(predicted_relationships)
    return GraphScoreEvidence(
        legacy=score_graph(expected_entities=ee, predicted_entities=pe,
                           expected_relationships=er, predicted_relationships=pr),
        entities=MetricCounts(len(ee & pe), len(pe), len(ee)),
        relationships=MetricCounts(len(er & pr), len(pr), len(er)),
    )
