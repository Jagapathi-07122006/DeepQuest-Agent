from deepquest.core import validate_request, decompose_question, organize_evidence, generate_brief


def sample():
    return {
        "question": "What factors influence urban air quality?",
        "sources": [
            {"id": "s1", "notes": "Traffic emissions contribute to urban air pollution. Green spaces affect local environmental conditions."},
            {"id": "s2", "notes": "Weather patterns can influence pollutant concentration in cities."}
        ]
    }


def test_valid_request():
    assert validate_request(sample()) == []


def test_empty_question_rejected():
    data = sample()
    data["question"] = " "
    assert any("question" in error for error in validate_request(data))


def test_duplicate_source_ids_rejected():
    data = sample()
    data["sources"][1]["id"] = "s1"
    assert any("duplicate" in error for error in validate_request(data))


def test_question_decomposition():
    parts = decompose_question("How do forests store carbon?")
    assert len(parts) == 3
    assert all("forests store carbon" in part for part in parts)


def test_evidence_keeps_source_id():
    evidence = organize_evidence(sample()["question"], sample()["sources"])
    assert evidence
    assert all(item["source_id"] in {"s1", "s2"} for item in evidence)


def test_brief_contains_limitations():
    result = generate_brief(sample())
    assert result["valid"]
    assert result["brief"]["limitations"]


def test_no_match_is_reported():
    data = {"question": "How do black holes evaporate?", "sources": [{"id": "s1", "notes": "Ocean currents shape coastal climates."}]}
    result = generate_brief(data)
    assert result["brief"]["candidate_evidence_count"] == 0
    assert any("No source-note" in gap for gap in result["brief"]["evidence_gaps"])
