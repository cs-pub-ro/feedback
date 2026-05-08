#!/usr/bin/env python3

"""
Integration test: generate-feedback -> process-feedback pipeline.

Uses a small in-memory dataset so no real pickle files from the repo are needed.
Verifies that:
- generate_feedback_data() produces JSON accepted by the processor (25 responses)
- num_entries_in_feedback() correctly reads the generated output
- The full write-and-read round-trip works
"""
import json
import pickle

import main as gen
import processor as proc


FEEDBACK_ID = 42
COURSE_NAME = "Integration Test Course"
TEACHER_NAME = "Test Teacher"
NUM_STUDENTS = 3


def _make_processor(tmp_path, feedback_files=None):
    courses = [{"id": 1, "shortname": "CS101", "fullname": COURSE_NAME, "category": 10}]
    categories = [{"id": 10, "name": "Test Category"}]
    courses4categories = {10: [1]}
    feedbacks = [{"id": FEEDBACK_ID, "course": 1}]

    for fname, data in [
        ("courses.p", courses),
        ("categories.p", categories),
        ("courses4categories.p", courses4categories),
        ("feedbacks.p", feedbacks),
    ]:
        with open(tmp_path / fname, "wb") as f:
            pickle.dump(data, f)

    fb_dir = tmp_path / "feedback_contents"
    fb_dir.mkdir()

    if feedback_files:
        for name, content in feedback_files.items():
            (fb_dir / name).write_text(json.dumps(content), encoding="utf-8")

    return proc.Processor(
        str(tmp_path / "courses.p"),
        str(tmp_path / "categories.p"),
        str(tmp_path / "courses4categories.p"),
        str(tmp_path / "feedbacks.p"),
        str(fb_dir),
        str(tmp_path / "users"),
    )


def test_generated_json_is_accepted_by_processor(tmp_path):
    """generate_feedback_data output written to disk is read correctly by processor."""
    payload = gen.generate_feedback_data(FEEDBACK_ID, COURSE_NAME, TEACHER_NAME, NUM_STUDENTS)

    p = _make_processor(tmp_path, {f"{FEEDBACK_ID}.json": payload})
    count = p.num_entries_in_feedback(FEEDBACK_ID)

    assert count == NUM_STUDENTS


def test_generated_json_has_25_responses(tmp_path):
    """Verify the generator produces exactly 25 responses per attempt (processor requirement)."""
    payload = gen.generate_feedback_data(FEEDBACK_ID, COURSE_NAME, TEACHER_NAME, 1)
    responses = payload["anonattempts"][0]["responses"]
    assert len(responses) == 25


def test_round_trip_file_write_and_read(tmp_path):
    """Write generated JSON to disk and read it back, ensuring no data is lost."""
    payload = gen.generate_feedback_data(FEEDBACK_ID, COURSE_NAME, TEACHER_NAME, NUM_STUDENTS)

    fb_dir = tmp_path / "feedback_contents"
    fb_dir.mkdir()
    out_file = fb_dir / f"{FEEDBACK_ID}.json"
    out_file.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    with open(out_file, encoding="utf-8") as f:
        loaded = json.load(f)

    assert loaded["totalanonattempts"] == NUM_STUDENTS
    assert len(loaded["anonattempts"]) == NUM_STUDENTS
    for attempt in loaded["anonattempts"]:
        assert len(attempt["responses"]) == 25


def test_processor_rejects_feedback_with_wrong_response_count(tmp_path):
    """Confirm processor returns -1 for non-25-response format (e.g. old 12-question schema)."""
    old_format = {
        "attempts": [],
        "totalattempts": 0,
        "anonattempts": [
            {
                "id": 1,
                "courseid": 0,
                "number": 1,
                "responses": [
                    {"id": i, "name": f"q{i}", "printval": "x", "rawval": "1"}
                    for i in range(12)
                ],
            }
        ],
        "totalanonattempts": 1,
        "warnings": [],
    }
    p = _make_processor(tmp_path, {f"{FEEDBACK_ID}.json": old_format})
    assert p.num_entries_in_feedback(FEEDBACK_ID) == -1
