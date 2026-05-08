#!/usr/bin/env python3

import main as gen

# ---------------------------------------------------------------------------
# load_config
# ---------------------------------------------------------------------------


def test_load_config_missing_file_returns_defaults():
    config = gen.load_config(filename="nonexistent_config_xyz.conf")
    assert config["min_students"] == 20
    assert config["max_students"] == 100
    assert config["output_dir"] == "feedback_contents"


def test_load_config_reads_values(tmp_path):
    conf_file = tmp_path / "test.conf"
    conf_file.write_text(
        "[GENERATOR]\nMIN_STUDENTS = 5\nMAX_STUDENTS = 15\nOUTPUT_DIR = out_dir\n"
    )
    config = gen.load_config(filename=str(conf_file))
    assert config["min_students"] == 5
    assert config["max_students"] == 15
    assert config["output_dir"] == "out_dir"


def test_load_config_missing_section_uses_fallbacks(tmp_path):
    conf_file = tmp_path / "test.conf"
    conf_file.write_text("[OTHER]\nFOO = bar\n")
    config = gen.load_config(filename=str(conf_file))
    assert config["min_students"] == 20
    assert config["max_students"] == 100


# ---------------------------------------------------------------------------
# get_random_response
# ---------------------------------------------------------------------------

def test_get_random_response_grade_is_string_int_between_5_and_10():
    for _ in range(50):
        printval, rawval = gen.get_random_response("grade")
        assert printval == rawval
        assert int(rawval) in range(5, 11)


def test_get_random_response_likert_rawval_in_range():
    valid_raw = {"1", "2", "3", "4", "5"}
    for _ in range(50):
        printval, rawval = gen.get_random_response("likert")
        assert rawval in valid_raw
        assert isinstance(printval, str) and len(printval) > 0


def test_get_random_response_percent_rawval_in_range():
    valid_raw = {"3", "4", "5"}
    for _ in range(50):
        printval, rawval = gen.get_random_response("percent")
        assert rawval in valid_raw


def test_get_random_response_unknown_type_returns_empty_strings():
    p, r = gen.get_random_response("unknown_type")
    assert p == ""
    assert r == ""


# ---------------------------------------------------------------------------
# generate_feedback_data
# ---------------------------------------------------------------------------

def test_generate_feedback_data_top_level_keys():
    data = gen.generate_feedback_data(1, "Test Course", "Test Teacher", 3)
    for key in ("attempts", "totalattempts", "anonattempts", "totalanonattempts", "warnings"):
        assert key in data


def test_generate_feedback_data_totalanonattempts_matches_list():
    num = 4
    data = gen.generate_feedback_data(1, "Test Course", "Test Teacher", num)
    assert data["totalanonattempts"] == num
    assert len(data["anonattempts"]) == num


def test_generate_feedback_data_attempt_structure():
    data = gen.generate_feedback_data(1, "Test Course", "Test Teacher", 2)
    for attempt in data["anonattempts"]:
        for field in ("id", "courseid", "number", "responses"):
            assert field in attempt
        assert isinstance(attempt["responses"], list)


def test_generate_feedback_data_responses_length_is_25():
    data = gen.generate_feedback_data(1, "Test Course", "Test Teacher", 2)
    for attempt in data["anonattempts"]:
        assert len(attempt["responses"]) == 25


def test_generate_feedback_data_response_entries_have_required_fields():
    data = gen.generate_feedback_data(1, "Test Course", "Test Teacher", 1)
    for response in data["anonattempts"][0]["responses"]:
        for field in ("id", "name", "printval", "rawval"):
            assert field in response


def test_generate_feedback_data_subject_is_course_name():
    data = gen.generate_feedback_data(1, "My Course", "My Teacher", 1)
    responses = data["anonattempts"][0]["responses"]
    subject = next(r for r in responses if r["name"] == "Subject")
    assert subject["printval"] == "My Course"
    assert subject["rawval"] == "My Course"


def test_generate_feedback_data_zero_students():
    data = gen.generate_feedback_data(1, "Test Course", "Test Teacher", 0)
    assert data["totalanonattempts"] == 0
    assert data["anonattempts"] == []


def test_generate_feedback_data_attempt_numbers_are_sequential():
    data = gen.generate_feedback_data(1, "Test Course", "Test Teacher", 3)
    numbers = [a["number"] for a in data["anonattempts"]]
    assert numbers == [1, 2, 3]
