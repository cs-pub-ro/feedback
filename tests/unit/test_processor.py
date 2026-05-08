#!/usr/bin/env python3

import json
import pickle
import pytest

import processor as proc


def _make_processor(tmp_path, feedback_files=None):
    """Build a minimal Processor backed by temp pickle files and optional JSON feedback files."""
    courses = [{"id": 1, "shortname": "CS101", "fullname": "Intro CS", "category": 10}]
    categories = [{"id": 10, "name": "Computer Science"}]
    courses4categories = {10: [1]}
    feedbacks = [{"id": 1, "course": 1}]

    courses_p = tmp_path / "courses.p"
    categories_p = tmp_path / "categories.p"
    c4c_p = tmp_path / "courses4categories.p"
    feedbacks_p = tmp_path / "feedbacks.p"

    for path, data in [
        (courses_p, courses),
        (categories_p, categories),
        (c4c_p, courses4categories),
        (feedbacks_p, feedbacks),
    ]:
        with open(path, "wb") as f:
            pickle.dump(data, f)

    fb_dir = tmp_path / "feedback_contents"
    fb_dir.mkdir()

    if feedback_files:
        for name, content in feedback_files.items():
            (fb_dir / name).write_text(json.dumps(content), encoding="utf-8")

    return proc.Processor(
        str(courses_p),
        str(categories_p),
        str(c4c_p),
        str(feedbacks_p),
        str(fb_dir),
        str(tmp_path / "users"),
    )


def _make_attempt(responses_count):
    return {
        "id": 1,
        "courseid": 0,
        "number": 1,
        "responses": [
            {"id": i, "name": f"q{i}", "printval": "val", "rawval": "1"}
            for i in range(responses_count)
        ],
    }


# ---------------------------------------------------------------------------
# num_entries_in_feedback
# ---------------------------------------------------------------------------

def test_num_entries_in_feedback_returns_count_for_25_responses(tmp_path):
    payload = {
        "attempts": [],
        "totalattempts": 0,
        "anonattempts": [_make_attempt(25), _make_attempt(25), _make_attempt(25)],
        "totalanonattempts": 3,
        "warnings": [],
    }
    p = _make_processor(tmp_path, {"1.json": payload})
    assert p.num_entries_in_feedback(1) == 3


def test_num_entries_in_feedback_returns_minus_one_for_wrong_response_count(tmp_path):
    payload = {
        "attempts": [],
        "totalattempts": 0,
        "anonattempts": [_make_attempt(12)],
        "totalanonattempts": 1,
        "warnings": [],
    }
    p = _make_processor(tmp_path, {"1.json": payload})
    assert p.num_entries_in_feedback(1) == -1


def test_num_entries_in_feedback_returns_zero_for_empty_anonattempts(tmp_path):
    payload = {
        "attempts": [],
        "totalattempts": 0,
        "anonattempts": [],
        "totalanonattempts": 0,
        "warnings": [],
    }
    p = _make_processor(tmp_path, {"1.json": payload})
    assert p.num_entries_in_feedback(1) == 0


def test_num_entries_in_feedback_returns_minus_one_when_key_missing(tmp_path):
    payload = {"attempts": [], "totalattempts": 0, "warnings": []}
    p = _make_processor(tmp_path, {"1.json": payload})
    assert p.num_entries_in_feedback(1) == -1


# ---------------------------------------------------------------------------
# is_course_feedback — documents the known typo bug
# ---------------------------------------------------------------------------

def test_is_course_feedback_raises_key_error_due_to_typo(tmp_path):
    """
    is_course_feedback contains a typo: 'anonattemtps' instead of 'anonattempts'.
    When anonattempts is non-empty, Python hits the misspelled key and raises KeyError.
    This test documents the bug so it is visible in CI.
    """
    payload = {
        "attempts": [],
        "totalattempts": 0,
        "anonattempts": [_make_attempt(25)],
        "totalanonattempts": 1,
        "warnings": [],
    }
    p = _make_processor(tmp_path, {"1.json": payload})
    with pytest.raises(KeyError, match="anonattemtps"):
        p.is_course_feedback(1)


def test_is_course_feedback_raises_key_error_even_for_empty_anonattempts(tmp_path):
    """
    The typo 'anonattemtps' is on the first line inside the `if 'anonattempts' in data`
    block, so KeyError is raised regardless of whether the list is empty or not.
    """
    payload = {
        "attempts": [],
        "totalattempts": 0,
        "anonattempts": [],
        "totalanonattempts": 0,
        "warnings": [],
    }
    p = _make_processor(tmp_path, {"1.json": payload})
    with pytest.raises(KeyError, match="anonattemtps"):
        p.is_course_feedback(1)
