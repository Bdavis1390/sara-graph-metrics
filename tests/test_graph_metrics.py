# SPDX-FileCopyrightText: 2026 Brandon Ray Davis
# SPDX-License-Identifier: MIT

from __future__ import annotations

from worldshepherd_sara.graph_metrics import score_graph


def test_graph_score_perfect_match():
    score = score_graph(
        expected_entities={"a", "b"},
        predicted_entities={"a", "b"},
        expected_relationships={"a->b:connects"},
        predicted_relationships={"a->b:connects"},
    )
    assert score.entity_precision == 1.0
    assert score.entity_recall == 1.0
    assert score.relationship_precision == 1.0
    assert score.relationship_recall == 1.0
    assert score.unsupported_entities == ()
    assert score.unsupported_relationships == ()


def test_graph_score_reports_unsupported_and_missed_content():
    score = score_graph(
        expected_entities={"a", "b", "c"},
        predicted_entities={"a", "b", "x"},
        expected_relationships={"a->b:connects", "b->c:feeds"},
        predicted_relationships={"a->b:connects", "b->x:feeds"},
    )
    assert score.entity_precision == 2 / 3
    assert score.entity_recall == 2 / 3
    assert score.relationship_precision == 0.5
    assert score.relationship_recall == 0.5
    assert score.unsupported_entities == ("x",)
    assert score.missed_entities == ("c",)
    assert score.unsupported_relationships == ("b->x:feeds",)
    assert score.missed_relationships == ("b->c:feeds",)


def test_counted_score_distinguishes_empty_prediction_from_perfect_precision():
    from worldshepherd_sara.graph_metrics import score_graph_with_counts
    for predicted, precision, recall in (([], None, 0.0),
                                          (["A"], 1.0, 1.0),
                                          (["B"], 0.0, 0.0)):
        report = score_graph_with_counts(
            expected_entities=["A"], predicted_entities=predicted,
            expected_relationships=[], predicted_relationships=[],
        )
        assert report.entities.predicted_count == len(predicted)
        assert report.entities.expected_count == 1
        assert report.entities.precision == precision
        assert report.entities.recall == recall
        assert report.relationships.precision is None
        assert report.relationships.recall is None
        assert report.legacy == score_graph(
            expected_entities=["A"], predicted_entities=predicted,
            expected_relationships=[], predicted_relationships=[],
        )


def test_counted_score_with_no_expected_labels():
    from worldshepherd_sara.graph_metrics import score_graph_with_counts
    report = score_graph_with_counts(
        expected_entities=[], predicted_entities=["A"],
        expected_relationships=[], predicted_relationships=["A->B"],
    )
    assert report.entities.precision == 0.0
    assert report.entities.recall is None
    assert report.relationships.precision == 0.0
    assert report.relationships.recall is None


def test_counted_score_preserves_set_semantics_and_single_use_iterators():
    from worldshepherd_sara.graph_metrics import score_graph_with_counts
    report = score_graph_with_counts(
        expected_entities=iter(["A", "A", "B"]),
        predicted_entities=iter(["A", "C", "C"]),
        expected_relationships=iter(["A->B", "A->B"]),
        predicted_relationships=iter(["A->B", "C->B"]),
    )
    assert (report.entities.true_positive, report.entities.predicted_count,
            report.entities.expected_count) == (1, 2, 2)
    assert (report.relationships.true_positive, report.relationships.predicted_count,
            report.relationships.expected_count) == (1, 2, 1)
    assert report.legacy.unsupported_entities == ("C",)
    assert report.legacy.missed_entities == ("B",)
    assert report.legacy.unsupported_relationships == ("C->B",)
